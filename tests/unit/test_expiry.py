"""
Unit Tests for Expiry Service
Owner: M3 - Phát Vĩnh
"""
import pytest
import sys
from pathlib import Path
from datetime import datetime, timedelta

sys.path.insert(0, str(Path(__file__).parent.parent.parent / 'ai_services'))

from features.expiry.expiry_service import ExpiryService


class TestExpiryService:
    """Test cases for expiry risk analysis."""
    
    def test_analyze_risk_returns_list(self):
        """TC-EX-001: Analyze risk should return a list."""
        service = ExpiryService()
        result = service.analyze_risk(days_threshold=30)
        
        assert isinstance(result, list)
    
    def test_risk_score_range(self):
        """TC-EX-002: Risk score should be between 0 and 1."""
        service = ExpiryService()
        result = service.analyze_risk(days_threshold=60)
        
        for item in result:
            assert 0 <= item['risk_score'] <= 1
    
    def test_critical_items_have_high_risk(self):
        """TC-EX-003: Items expiring in <= 7 days should have risk >= 0.9."""
        service = ExpiryService()
        result = service.analyze_risk(days_threshold=60)
        
        for item in result:
            if item['days_remaining'] <= 7:
                assert item['risk_score'] >= 0.9
    
    def test_fefo_order_sorted_by_expiry(self):
        """TC-EX-004: FEFO order should be sorted by expiry date."""
        service = ExpiryService()
        result = service.get_fefo_order()
        
        assert result['success'] is True
        assert 'fefo_order' in result
        
        # Check if sorted
        dates = [item['expiry_date'] for item in result['fefo_order']]
        assert dates == sorted(dates)
    
    def test_recommended_action_not_empty(self):
        """TC-EX-005: Recommended action should not be empty."""
        service = ExpiryService()
        result = service.analyze_risk(days_threshold=60)
        
        for item in result:
            assert item['recommended_action'] != ''
