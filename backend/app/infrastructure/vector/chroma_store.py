from functools import lru_cache
from typing import Any

import chromadb

from app.core.config import get_settings


class ChromaStore:
    def __init__(self, host: str, port: int, collection_name: str) -> None:
        self._client = chromadb.HttpClient(host=host, port=port)
        self._collection = self._client.get_or_create_collection(
            name=collection_name,
            metadata={"hnsw:space": "cosine"},
        )

    def add_chunks(
        self,
        *,
        ids: list[str],
        embeddings: list[list[float]],
        documents: list[str],
        metadatas: list[dict[str, Any]],
    ) -> None:
        self._collection.add(
            ids=ids,
            embeddings=embeddings,
            documents=documents,
            metadatas=metadatas,
        )

    def query(
        self,
        query_embedding: list[float],
        user_id: int,
        top_k: int,
    ) -> list[dict[str, Any]]:
        results = self._collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k,
            where={"user_id": user_id},
            include=["documents", "metadatas", "distances"],
        )

        chunks: list[dict[str, Any]] = []
        if not results["ids"] or not results["ids"][0]:
            return chunks

        for i, chunk_id in enumerate(results["ids"][0]):
            metadata = results["metadatas"][0][i] if results["metadatas"] else {}
            distance = results["distances"][0][i] if results["distances"] else None
            chunks.append(
                {
                    "id": chunk_id,
                    "text": results["documents"][0][i] if results["documents"] else "",
                    "metadata": metadata or {},
                    "distance": distance,
                }
            )
        return chunks

    def delete_by_document(self, document_id: int) -> None:
        self._collection.delete(where={"document_id": document_id})


@lru_cache
def get_chroma_store() -> ChromaStore:
    settings = get_settings()
    return ChromaStore(settings.chroma_host, settings.chroma_port, settings.chroma_collection)
