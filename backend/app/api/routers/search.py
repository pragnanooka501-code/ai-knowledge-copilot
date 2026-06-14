from fastapi import APIRouter, Depends

from app.api.deps import get_current_user_id, get_search_service
from app.application.schemas.search import SearchRequest, SearchResponse
from app.application.services.search_service import SearchService

router = APIRouter(prefix="/search", tags=["search"])


@router.post("", response_model=SearchResponse)
def semantic_search(
    data: SearchRequest,
    user_id: int = Depends(get_current_user_id),
    search_service: SearchService = Depends(get_search_service),
) -> SearchResponse:
    return search_service.search(user_id, data)
