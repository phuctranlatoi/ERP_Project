"""
Unit Tests for Forecast Service
Owner: M3 - Phát Vĩnh
"""
import pytest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent.parent / 'ai_services'))

from features.forecasting.forecast_service import ForecastService


class TestForecastService:
    """Test cases for Prophet forecasting."""
    
    def test_train_creates_model(self, sample_sales_history):
        """TC-FC-001: Training should create a model."""
        service = ForecastService()
        model = service.train(sample_sales_history)
        
        assert model is not None
        assert service.model is not None
    
    def test_predict_returns_list(self, sample_sales_history):
        """TC-FC-002: Predict should return a list of forecasts."""
        service = ForecastService()
        service.train(sample_sales_history)
        
        result = service.predict(product_ids=[1, 2], periods=7)
        
        assert isinstance(result, list)
        assert len(result) > 0
    
    def test_forecast_has_required_fields(self, sample_sales_history):
        """TC-FC-003: Each forecast should have required fields."""
        service = ForecastService()
        service.train(sample_sales_history)
        
        result = service.predict(product_ids=[1], periods=7)
        
        required_fields = ['product_id', 'date', 'predicted_qty', 'lower_bound', 'upper_bound']
        for item in result:
            for field in required_fields:
                assert field in item
    
    def test_predicted_qty_non_negative(self, sample_sales_history):
        """TC-FC-004: Predicted quantity should be non-negative."""
        service = ForecastService()
        service.train(sample_sales_history)
        
        result = service.predict(product_ids=[1], periods=7)
        
        for item in result:
            assert item['predicted_qty'] >= 0
    
    def test_predict_without_training_raises_error(self):
        """TC-FC-005: Predict without training should raise error."""
        service = ForecastService()
        service.model = None  # Ensure no model
        
        with pytest.raises(ValueError):
            service.predict(product_ids=[1], periods=7)
