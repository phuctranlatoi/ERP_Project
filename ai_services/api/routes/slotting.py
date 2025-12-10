"""
Slotting (Product Clustering) API Routes
Owner: M5 - Hoàng Nhẩn
"""
from fastapi import APIRouter, HTTPException
from api.schemas import SlottingRequest, SlottingResponse
from features.slotting.slotting_service import SlottingService

router = APIRouter()
service = SlottingService()


@router.post("/slotting", response_model=SlottingResponse)
async def get_slotting(request: SlottingRequest):
    """Cluster products based on sales frequency (ABC analysis)."""
    try:
        result = service.cluster_products(request.n_clusters)
        return SlottingResponse(success=True, clusters=result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/slotting/zones")
async def get_zone_recommendations():
    """Get warehouse zone recommendations based on clustering."""
    try:
        return service.get_zone_recommendations()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
