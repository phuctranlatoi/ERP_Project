"""
API Request/Response Schemas
"""
from pydantic import BaseModel
from typing import List, Optional
from datetime import date


# ============ Forecasting (M5) ============
class ForecastRequest(BaseModel):
    product_ids: List[int]
    periods: int = 30  # days to forecast


class ForecastItem(BaseModel):
    product_id: int
    date: date
    predicted_qty: float
    lower_bound: float
    upper_bound: float


class ForecastResponse(BaseModel):
    success: bool
    forecasts: List[ForecastItem]


# ============ Slotting (M5) ============
class SlottingRequest(BaseModel):
    n_clusters: int = 3  # A, B, C classification


class ProductCluster(BaseModel):
    product_id: int
    cluster: str  # A, B, C
    sales_frequency: float
    recommended_zone: str


class SlottingResponse(BaseModel):
    success: bool
    clusters: List[ProductCluster]


# ============ Expiry (M6) ============
class ExpiryRequest(BaseModel):
    warehouse_id: Optional[int] = None
    days_threshold: int = 30


class ExpiryRiskItem(BaseModel):
    product_id: int
    lot_id: str
    expiry_date: date
    days_remaining: int
    risk_score: float  # 0-1
    recommended_action: str


class ExpiryResponse(BaseModel):
    success: bool
    at_risk_items: List[ExpiryRiskItem]


# ============ Routing (M6) ============
class RoutingRequest(BaseModel):
    picking_list: List[int]  # product_ids to pick


class RouteStep(BaseModel):
    sequence: int
    location: str
    product_id: int


class RoutingResponse(BaseModel):
    success: bool
    optimized_route: List[RouteStep]
    estimated_time_saved: float  # percentage
