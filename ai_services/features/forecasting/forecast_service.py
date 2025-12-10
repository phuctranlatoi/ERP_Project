"""
Demand Forecasting Service using Prophet
Owner: M5 - Hoàng Nhẩn
"""
import pandas as pd
import numpy as np
from prophet import Prophet
import joblib
from pathlib import Path
from typing import List
from config import FORECAST_MODEL_PATH


class ForecastService:
    """Service for demand forecasting using Facebook Prophet."""
    
    def __init__(self):
        self.model = None
        self.model_path = Path(FORECAST_MODEL_PATH)
        self._load_model()
    
    def _load_model(self):
        """Load trained model if exists."""
        if self.model_path.exists():
            self.model = joblib.load(self.model_path)
    
    def train(self, sales_data: pd.DataFrame = None):
        """
        Train Prophet model with sales history.
        
        Args:
            sales_data: DataFrame with columns ['ds', 'y'] (date, quantity)
        """
        if sales_data is None:
            # Load from default path
            sales_data = self._load_sales_data()
        
        # Prophet requires 'ds' and 'y' columns
        self.model = Prophet(
            yearly_seasonality=True,
            weekly_seasonality=True,
            daily_seasonality=False,
            seasonality_mode='multiplicative'
        )
        
        # Add Vietnamese holidays
        self.model.add_country_holidays(country_name='VN')
        
        self.model.fit(sales_data)
        
        # Save model
        self.model_path.parent.mkdir(parents=True, exist_ok=True)
        joblib.dump(self.model, self.model_path)
        
        return self.model
    
    def predict(self, product_ids: List[int], periods: int = 30) -> List[dict]:
        """
        Generate forecast for specified products.
        
        Args:
            product_ids: List of product IDs to forecast
            periods: Number of days to forecast
            
        Returns:
            List of forecast items
        """
        if self.model is None:
            raise ValueError("Model not trained. Call train() first.")
        
        # Create future dataframe
        future = self.model.make_future_dataframe(periods=periods)
        forecast = self.model.predict(future)
        
        results = []
        for _, row in forecast.tail(periods).iterrows():
            for product_id in product_ids:
                results.append({
                    "product_id": product_id,
                    "date": row['ds'].date(),
                    "predicted_qty": max(0, row['yhat']),
                    "lower_bound": max(0, row['yhat_lower']),
                    "upper_bound": row['yhat_upper']
                })
        
        return results
    
    def _load_sales_data(self) -> pd.DataFrame:
        """Load and prepare sales data for training."""
        # TODO: Load from Odoo or CSV
        # Placeholder - return sample data
        dates = pd.date_range(start='2024-06-01', end='2024-12-01', freq='D')
        data = pd.DataFrame({
            'ds': dates,
            'y': np.random.randint(100, 500, len(dates))
        })
        return data
