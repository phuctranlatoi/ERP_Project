"""
Integration Tests for Odoo Connection
Owner: M3 - Phát Vĩnh
"""
import pytest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent.parent / 'ai_services'))

from integrations.odoo_client import OdooClient
from integrations.sync_service import SyncService


class TestOdooConnection:
    """Test Odoo connection and basic operations."""
    
    def test_odoo_client_connects(self):
        """TC-ODOO-001: Odoo client should connect successfully."""
        client = OdooClient()
        assert client.connect() is True
    
    def test_odoo_client_can_read_products(self):
        """TC-ODOO-002: Should be able to read products from Odoo."""
        client = OdooClient()
        client.connect()
        
        products = client.get_products(limit=5)
        assert isinstance(products, list)
        assert len(products) > 0
    
    def test_odoo_client_can_read_sales_data(self):
        """TC-ODOO-003: Should be able to read sales data."""
        client = OdooClient()
        client.connect()
        
        sales_data = client.get_sales_data(days=30)
        assert isinstance(sales_data, list)
    
    def test_odoo_client_can_update_forecast(self):
        """TC-ODOO-004: Should be able to update forecast fields."""
        client = OdooClient()
        client.connect()
        
        result = client.update_product_forecast(
            product_id=1, 
            forecast_qty=100.0,
            forecast_date='2024-12-20'
        )
        assert result is True


class TestSyncService:
    """Test sync service operations."""
    
    def test_sync_service_initializes(self):
        """TC-SYNC-001: Sync service should initialize properly."""
        sync = SyncService()
        assert sync is not None
    
    def test_sync_forecast_to_odoo(self):
        """TC-SYNC-002: Should sync forecast results to Odoo."""
        sync = SyncService()
        
        forecast_data = [
            {
                'product_id': 1,
                'predicted_qty': 150.0,
                'date': '2024-12-20',
                'confidence': 0.85
            }
        ]
        
        result = sync.sync_forecast_to_odoo(forecast_data)
        assert result['success'] is True
    
    def test_sync_slotting_to_odoo(self):
        """TC-SYNC-003: Should sync slotting results to Odoo."""
        sync = SyncService()
        
        slotting_data = [
            {
                'product_id': 1,
                'cluster': 'A',
                'recommended_zone': 'ZONE_A',
                'priority': 'HIGH'
            }
        ]
        
        result = sync.sync_slotting_to_odoo(slotting_data)
        assert result['success'] is True
    
    def test_sync_expiry_alerts_to_odoo(self):
        """TC-SYNC-004: Should sync expiry alerts to Odoo."""
        sync = SyncService()
        
        expiry_data = [
            {
                'product_id': 1,
                'lot_id': 'LOT001',
                'risk_score': 0.95,
                'days_remaining': 5,
                'recommended_action': 'URGENT_SALE'
            }
        ]
        
        result = sync.sync_expiry_alerts_to_odoo(expiry_data)
        assert result['success'] is True


class TestDataFlow:
    """Test complete data flow between AI and Odoo."""
    
    def test_full_forecast_workflow(self):
        """TC-FLOW-001: Complete forecast workflow."""
        # 1. Get data from Odoo
        client = OdooClient()
        client.connect()
        sales_data = client.get_sales_data(days=90)
        
        # 2. Process with AI (mock)
        forecast_results = [
            {
                'product_id': 1,
                'predicted_qty': 200.0,
                'date': '2024-12-25'
            }
        ]
        
        # 3. Sync back to Odoo
        sync = SyncService()
        result = sync.sync_forecast_to_odoo(forecast_results)
        
        assert result['success'] is True
    
    def test_full_slotting_workflow(self):
        """TC-FLOW-002: Complete slotting workflow."""
        # 1. Get products from Odoo
        client = OdooClient()
        client.connect()
        products = client.get_products()
        
        # 2. Process with AI (mock)
        slotting_results = [
            {
                'product_id': p['id'],
                'cluster': 'A' if p['id'] % 3 == 0 else 'B',
                'recommended_zone': f'ZONE_{p["id"] % 3}'
            }
            for p in products[:5]
        ]
        
        # 3. Sync back to Odoo
        sync = SyncService()
        result = sync.sync_slotting_to_odoo(slotting_results)
        
        assert result['success'] is True