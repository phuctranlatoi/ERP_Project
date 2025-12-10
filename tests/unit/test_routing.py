"""
Unit Tests for Routing Service
Owner: M3 - Phát Vĩnh
"""
import pytest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent.parent / 'ai_services'))

from features.routing.routing_service import RoutingService


class TestRoutingService:
    """Test cases for Genetic Algorithm routing."""
    
    def test_optimize_returns_dict(self):
        """TC-RT-001: Optimize should return a dictionary."""
        service = RoutingService()
        result = service.optimize(picking_list=[1, 2, 3, 4, 5])
        
        assert isinstance(result, dict)
    
    def test_optimize_has_route_and_time_saved(self):
        """TC-RT-002: Result should have route and time_saved."""
        service = RoutingService()
        result = service.optimize(picking_list=[1, 2, 3, 4, 5])
        
        assert 'route' in result
        assert 'time_saved' in result
    
    def test_route_has_correct_length(self):
        """TC-RT-003: Route should have same length as picking list."""
        service = RoutingService()
        picking_list = [1, 2, 3, 4, 5]
        result = service.optimize(picking_list=picking_list)
        
        assert len(result['route']) == len(picking_list)
    
    def test_route_step_has_required_fields(self):
        """TC-RT-004: Each route step should have required fields."""
        service = RoutingService()
        result = service.optimize(picking_list=[1, 2, 3])
        
        required_fields = ['sequence', 'location', 'product_id']
        for step in result['route']:
            for field in required_fields:
                assert field in step
    
    def test_time_saved_non_negative(self):
        """TC-RT-005: Time saved should be non-negative."""
        service = RoutingService()
        result = service.optimize(picking_list=[1, 2, 3, 4, 5])
        
        assert result['time_saved'] >= 0
    
    def test_single_item_returns_simple_route(self):
        """TC-RT-006: Single item should return simple route."""
        service = RoutingService()
        result = service.optimize(picking_list=[1])
        
        assert len(result['route']) == 1
        assert result['time_saved'] == 0
