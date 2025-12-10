"""
Integration Tests for AI API Endpoints
Owner: M3 - Phát Vĩnh
"""
import pytest
import requests


class TestForecastAPI:
    """Integration tests for Forecast API."""
    
    def test_forecast_endpoint_returns_200(self, ai_service_url):
        """TC-API-001: Forecast endpoint should return 200."""
        response = requests.post(
            f"{ai_service_url}/api/v1/forecast",
            json={"product_ids": [1, 2, 3], "periods": 7}
        )
        assert response.status_code == 200
    
    def test_forecast_response_structure(self, ai_service_url):
        """TC-API-002: Forecast response should have correct structure."""
        response = requests.post(
            f"{ai_service_url}/api/v1/forecast",
            json={"product_ids": [1], "periods": 7}
        )
        data = response.json()
        
        assert 'success' in data
        assert 'forecasts' in data


class TestSlottingAPI:
    """Integration tests for Slotting API."""
    
    def test_slotting_endpoint_returns_200(self, ai_service_url):
        """TC-API-003: Slotting endpoint should return 200."""
        response = requests.post(
            f"{ai_service_url}/api/v1/slotting",
            json={"n_clusters": 3}
        )
        assert response.status_code == 200
    
    def test_slotting_response_structure(self, ai_service_url):
        """TC-API-004: Slotting response should have correct structure."""
        response = requests.post(
            f"{ai_service_url}/api/v1/slotting",
            json={"n_clusters": 3}
        )
        data = response.json()
        
        assert 'success' in data
        assert 'clusters' in data


class TestExpiryAPI:
    """Integration tests for Expiry API."""
    
    def test_expiry_endpoint_returns_200(self, ai_service_url):
        """TC-API-005: Expiry endpoint should return 200."""
        response = requests.post(
            f"{ai_service_url}/api/v1/expiry",
            json={"days_threshold": 30}
        )
        assert response.status_code == 200


class TestRoutingAPI:
    """Integration tests for Routing API."""
    
    def test_routing_endpoint_returns_200(self, ai_service_url):
        """TC-API-006: Routing endpoint should return 200."""
        response = requests.post(
            f"{ai_service_url}/api/v1/routing",
            json={"picking_list": [1, 2, 3, 4, 5]}
        )
        assert response.status_code == 200
    
    def test_routing_returns_optimized_route(self, ai_service_url):
        """TC-API-007: Routing should return optimized route."""
        response = requests.post(
            f"{ai_service_url}/api/v1/routing",
            json={"picking_list": [1, 2, 3, 4, 5]}
        )
        data = response.json()
        
        assert 'optimized_route' in data
        assert 'estimated_time_saved' in data


class TestHealthCheck:
    """Health check tests."""
    
    def test_health_endpoint(self, ai_service_url):
        """TC-API-008: Health endpoint should return healthy."""
        response = requests.get(f"{ai_service_url}/health")
        assert response.status_code == 200
        assert response.json()['status'] == 'healthy'
