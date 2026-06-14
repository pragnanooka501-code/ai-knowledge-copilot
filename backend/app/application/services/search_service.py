from app.application.schemas.search import SearchRequest, SearchResponse, SearchResult
from app.core.config import get_settings
from app.infrastructure.embeddings.embedding_service import EmbeddingService
from app.infrastructure.vector.chroma_store import ChromaStore

settings = get_settings()


class SearchService:
    def __init__(
        self,
        chroma_store: ChromaStore,
        embedding_service: EmbeddingService,
    ) -> None:
        self._chroma_store = chroma_store
        self._embedding_service = embedding_service

    def search(self, user_id: int, request: SearchRequest) -> SearchResponse:
        embedding = self._embedding_service.embed_query(request.query)
        chunks = self._chroma_store.query(
            query_embedding=embedding,
            user_id=user_id,
            top_k=request.top_k,
        )

        results = []
        for chunk in chunks:
            metadata = chunk.get("metadata", {})
            results.append(
                SearchResult(
                    chunk_id=chunk["id"],
                    text=chunk["text"],
                    document_id=metadata.get("document_id"),
                    original_filename=metadata.get("original_filename"),
                    score=chunk.get("distance"),
                )
            )

        return SearchResponse(query=request.query, results=results)
