"""
Pytest Configuration and Fixtures
Owner: M3 - Phát Vĩnh
"""
import pytest
import pandas as pd
from datetime import datetime, timedelta


@pytest.fixture
def sample_products():
    """Sample product data for testing."""
    return pd.DataFrame({
        'product_id': range(1, 11),
        'name': [f'Product {i}' for i in range(1, 11)],
        'sales_frequency': [100, 80, 60, 40, 20, 90, 70, 50, 30, 10],
        'total_quantity': [1000, 800, 600, 400, 200, 900, 700, 500, 300, 100],
        'avg_order_size': [10, 8, 6, 4, 2, 9, 7, 5, 3, 1]
    })


@pytest.fixture
def sample_sales_history():
    """Sample sales history for testing."""
    dates = pd.date_range(start='2024-06-01', end='2024-12-01', freq='D')
    return pd.DataFrame({
        'ds': dates,
        'y': [100 + i % 50 for i in range(len(dates))]
    })


@pytest.fixture
def sample_inventory():
    """Sample inventory with expiry dates."""
    today = datetime.now().date()
    return pd.DataFrame({
        'product_id': [1, 2, 3, 4, 5],
        'lot_id': ['LOT001', 'LOT002', 'LOT003', 'LOT004', 'LOT005'],
        'expiry_date': [
            today + timedelta(days=5),
            today + timedelta(days=10),
            today + timedelta(days=25),
            today + timedelta(days=45),
            today + timedelta(days=60)
        ],
        'quantity': [100, 200, 150, 300, 250]
    })


@pytest.fixture
def ai_service_url():
    """AI service URL for integration tests."""
    return "http://localhost:8000"
