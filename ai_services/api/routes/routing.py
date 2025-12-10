"""
Warehouse Routing Optimization API Routes
Owner: M6 - Hoàng Phúc
"""
from fastapi import APIRouter, HTTPException
from api.schemas import RoutingRequest, RoutingResponse
from features.routing.routing_service import RoutingService

router = APIRouter()
service = RoutingService()


@router.post("/routing", response_model=RoutingResponse)
async def optimize_route(request: RoutingRequest):
    """Optimize picking route using Genetic Algorithm."""
    try:
        result = service.optimize(request.picking_list)
        return RoutingResponse(
            success=True,
            optimized_route=result["route"],
            estimated_time_saved=result["time_saved"]
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
