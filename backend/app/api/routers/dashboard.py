from fastapi import APIRouter, Depends

from app.api.deps import get_current_user_id, get_dashboard_service
from app.application.schemas.dashboard import DashboardStatsResponse
from app.application.services.dashboard_service import DashboardService

router = APIRouter(prefix="/dashboard", tags=["dashboard"])


@router.get("/stats", response_model=DashboardStatsResponse)
def get_dashboard_stats(
    user_id: int = Depends(get_current_user_id),
    dashboard_service: DashboardService = Depends(get_dashboard_service),
) -> DashboardStatsResponse:
    return dashboard_service.get_stats(user_id)
