"""
Forecasting API Routes
Owner: M5 - Hoàng Nhẩn
"""
from fastapi import APIRouter, HTTPException
from api.schemas import ForecastRequest, ForecastResponse
from features.forecasting.forecast_service import ForecastService

router = APIRouter()
service = ForecastService()


@router.post("/forecast", response_model=ForecastResponse)
async def get_forecast(request: ForecastRequest):
    """Generate demand forecast for products."""
    try:
        result = service.predict(request.product_ids, request.periods)
        return ForecastResponse(success=True, forecasts=result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/forecast/train")
async def train_model():
    """Retrain forecast model with latest data."""
    try:
        service.train()
        return {"success": True, "message": "Model trained successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
