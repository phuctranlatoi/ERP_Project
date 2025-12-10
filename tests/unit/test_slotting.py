"""
Unit Tests for Slotting Service
Owner: M3 - Phát Vĩnh
"""
import pytest
import sys
from pathlib import Path

# Add ai_services to path
sys.path.insert(0, str(Path(__file__).parent.parent.parent / 'ai_services'))

from features.slotting.slotting_service import SlottingService


class TestSlottingService:
    """Test cases for K-Means clustering."""
    
    def test_cluster_products_returns_list(self, sample_products):
        """TC-SL-001: Cluster products should return a list."""
        service = SlottingService()
        result = service.cluster_products(n_clusters=3)
        
        assert isinstance(result, list)
        assert len(result) > 0
    
    def test_cluster_has_required_fields(self, sample_products):
        """TC-SL-002: Each cluster item should have required fields."""
        service = SlottingService()
        result = service.cluster_products(n_clusters=3)
        
        required_fields = ['product_id', 'cluster', 'sales_frequency', 'recommended_zone']
        for item in result:
            for field in required_fields:
                assert field in item
    
    def test_cluster_values_are_valid(self, sample_products):
        """TC-SL-003: Cluster values should be A, B, or C."""
        service = SlottingService()
        result = service.cluster_products(n_clusters=3)
        
        valid_clusters = ['A', 'B', 'C']
        for item in result:
            assert item['cluster'] in valid_clusters
    
    def test_zone_recommendations(self, sample_products):
        """TC-SL-004: Zone recommendations should have correct structure."""
        service = SlottingService()
        result = service.get_zone_recommendations()
        
        assert 'zone_a_products' in result
        assert 'zone_b_products' in result
        assert 'zone_c_products' in result
        assert 'recommendations' in result
