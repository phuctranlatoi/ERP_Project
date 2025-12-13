"""
End-to-End Tests for Complete Workflows
Owner: M3 - Phát Vĩnh
"""
import pytest
import requests
import time
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent.parent / 'ai_services'))

from integrations.odoo_client import OdooClient
from integrations.sync_service import SyncService


class TestCompleteWorkflows:
    """End-to-end workflow tests."""
    
    def test_forecast_to_odoo_update_workflow(self, ai_service_url):
        """TC-E2E-001: AI forecast → Update product.x_forecast_qty in Odoo."""
        # Step 1: Call AI forecast API
        response = requests.post(
            f"{ai_service_url}/api/v1/forecast",
            json={"product_ids": [1, 2, 3], "periods": 7}
        )
        assert response.status_code == 200
        forecast_data = response.json()
        
        # Step 2: Verify forecast structure
        assert 'forecasts' in forecast_data
        assert len(forecast_data['forecasts']) > 0
        
        # Step 3: Sync to Odoo
        sync = SyncService()
        result = sync.sync_forecast_to_odoo(forecast_data['forecasts'])
        assert result['success'] is True
        
        # Step 4: Verify in Odoo
        client = OdooClient()
        client.connect()
        product = client.get_product_by_id(1)
        assert 'x_forecast_qty' in product
    
    def test_slotting_to_odoo_update_workflow(self, ai_service_url):
        """TC-E2E-002: AI cluster → Update product.x_ai_cluster in Odoo."""
        # Step 1: Call AI slotting API
        response = requests.post(
            f"{ai_service_url}/api/v1/slotting",
            json={"n_clusters": 3}
        )
        assert response.status_code == 200
        slotting_data = response.json()
        
        # Step 2: Verify slotting structure
        assert 'clusters' in slotting_data
        assert len(slotting_data['clusters']) > 0
        
        # Step 3: Sync to Odoo
        sync = SyncService()
        result = sync.sync_slotting_to_odoo(slotting_data['clusters'])
        assert result['success'] is True
        
        # Step 4: Verify in Odoo
        client = OdooClient()
        client.connect()
        product = client.get_product_by_id(1)
        assert 'x_ai_cluster' in product
    
    def test_expiry_alert_workflow(self, ai_service_url):
        """TC-E2E-003: Lot near expiry → Risk score calculated → Alert created."""
        # Step 1: Call AI expiry API
        response = requests.post(
            f"{ai_service_url}/api/v1/expiry",
            json={"days_threshold": 30}
        )
        assert response.status_code == 200
        expiry_data = response.json()
        
        # Step 2: Verify expiry analysis
        assert 'at_risk_items' in expiry_data
        
        # Step 3: Check high-risk items
        high_risk_items = [
            item for item in expiry_data['at_risk_items'] 
            if item['risk_score'] >= 0.8
        ]
        
        # Step 4: Sync alerts to Odoo
        if high_risk_items:
            sync = SyncService()
            result = sync.sync_expiry_alerts_to_odoo(high_risk_items)
            assert result['success'] is True
    
    def test_full_picking_workflow(self, ai_service_url):
        """TC-E2E-004: Order → FEFO → Route Optimize → Pick."""
        # Step 1: Get FEFO order
        fefo_response = requests.get(f"{ai_service_url}/api/v1/expiry/fefo")
        assert fefo_response.status_code == 200
        fefo_data = fefo_response.json()
        
        # Step 2: Extract picking list
        picking_list = [item['product_id'] for item in fefo_data['fefo_order'][:5]]
        
        # Step 3: Optimize route
        route_response = requests.post(
            f"{ai_service_url}/api/v1/routing",
            json={"picking_list": picking_list}
        )
        assert route_response.status_code == 200
        route_data = route_response.json()
        
        # Step 4: Verify optimized route
        assert 'optimized_route' in route_data
        assert 'estimated_time_saved' in route_data
        assert len(route_data['optimized_route']) == len(picking_list)
        
        # Step 5: Simulate picking execution
        picking_result = {
            'order_id': 'ORD001',
            'picked_items': route_data['optimized_route'],
            'total_time': 300 - route_data['estimated_time_saved'],
            'efficiency_gain': route_data['estimated_time_saved']
        }
        
        assert picking_result['total_time'] > 0
        assert picking_result['efficiency_gain'] >= 0


class TestStressTests:
    """Stress and performance tests."""
    
    def test_forecast_500_products(self, ai_service_url):
        """TC-STRESS-001: Forecast for 500 products should complete in reasonable time."""
        start_time = time.time()
        
        # Test with 500 products
        product_ids = list(range(1, 501))
        response = requests.post(
            f"{ai_service_url}/api/v1/forecast",
            json={"product_ids": product_ids, "periods": 30},
            timeout=300  # 5 minutes max
        )
        
        end_time = time.time()
        execution_time = end_time - start_time
        
        assert response.status_code == 200
        assert execution_time < 300  # Should complete within 5 minutes
        
        data = response.json()
        assert len(data['forecasts']) == 500 * 30  # 500 products * 30 days
    
    def test_slotting_large_dataset(self, ai_service_url):
        """TC-STRESS-002: Slotting with large dataset should be stable."""
        response = requests.post(
            f"{ai_service_url}/api/v1/slotting",
            json={"n_clusters": 5, "max_products": 1000}
        )
        
        assert response.status_code == 200
        data = response.json()
        assert len(data['clusters']) <= 1000
    
    def test_concurrent_api_calls(self, ai_service_url):
        """TC-STRESS-003: Concurrent API calls should not fail."""
        import concurrent.futures
        
        def make_forecast_call():
            return requests.post(
                f"{ai_service_url}/api/v1/forecast",
                json={"product_ids": [1, 2, 3], "periods": 7}
            )
        
        # Make 10 concurrent calls
        with concurrent.futures.ThreadPoolExecutor(max_workers=10) as executor:
            futures = [executor.submit(make_forecast_call) for _ in range(10)]
            results = [future.result() for future in concurrent.futures.as_completed(futures)]
        
        # All calls should succeed
        for response in results:
            assert response.status_code == 200


class TestErrorHandling:
    """Test error handling and edge cases."""
    
    def test_invalid_product_ids(self, ai_service_url):
        """TC-ERROR-001: Invalid product IDs should return proper error."""
        response = requests.post(
            f"{ai_service_url}/api/v1/forecast",
            json={"product_ids": [-1, 0, 999999], "periods": 7}
        )
        
        # Should handle gracefully, not crash
        assert response.status_code in [200, 400, 422]
    
    def test_empty_picking_list(self, ai_service_url):
        """TC-ERROR-002: Empty picking list should return appropriate response."""
        response = requests.post(
            f"{ai_service_url}/api/v1/routing",
            json={"picking_list": []}
        )
        
        assert response.status_code in [200, 400]
        if response.status_code == 200:
            data = response.json()
            assert data['optimized_route'] == []
    
    def test_odoo_connection_failure_handling(self):
        """TC-ERROR-003: Should handle Odoo connection failures gracefully."""
        # Mock Odoo client with invalid credentials
        client = OdooClient(
            url="http://invalid-url",
            db="invalid_db",
            username="invalid_user",
            password="invalid_pass"
        )
        
        # Should not crash, should return False
        result = client.connect()
        assert result is False