"""
Expiry Risk API Routes
Owner: M6 - Hoàng Phúc
"""
from fastapi import APIRouter, HTTPException
from api.schemas import ExpiryRequest, ExpiryResponse
from features.expiry.expiry_service import ExpiryService

router = APIRouter()
service = ExpiryService()


@router.post("/expiry", response_model=ExpiryResponse)
async def get_expiry_risk(request: ExpiryRequest):
    """Analyze expiry risk for inventory items."""
    try:
        result = service.analyze_risk(
            warehouse_id=request.warehouse_id,
            days_threshold=request.days_threshold
        )
        return ExpiryResponse(success=True, at_risk_items=result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/expiry/fefo")
async def get_fefo_order():
    """Get FEFO (First Expiry First Out) picking order."""
    try:
        return service.get_fefo_order()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
