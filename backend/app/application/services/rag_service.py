from app.core.config import get_settings
from app.infrastructure.embeddings.embedding_service import EmbeddingService
from app.infrastructure.llm.gemini_service import GeminiService
from app.infrastructure.vector.chroma_store import ChromaStore

settings = get_settings()

SYSTEM_INSTRUCTION = """You are an AI Knowledge Copilot. Answer the user's question using ONLY the provided context from their uploaded documents.
If the context does not contain enough information, say so clearly and do not invent facts.
Be concise, accurate, and helpful. When relevant, mention which document the information comes from."""


class RAGService:
    def __init__(
        self,
        chroma_store: ChromaStore,
        embedding_service: EmbeddingService,
        gemini_service: GeminiService,
    ) -> None:
        self._chroma_store = chroma_store
        self._embedding_service = embedding_service
        self._gemini_service = gemini_service

    def answer(
        self,
        question: str,
        user_id: int,
        chat_history: list[dict[str, str]] | None = None,
    ) -> tuple[str, list[dict]]:
        query_embedding = self._embedding_service.embed_query(question)
        chunks = self._chroma_store.query(
            query_embedding=query_embedding,
            user_id=user_id,
            top_k=settings.rag_top_k,
        )

        context_blocks = []
        sources: list[dict] = []
        for i, chunk in enumerate(chunks, start=1):
            metadata = chunk.get("metadata", {})
            filename = metadata.get("original_filename", "Unknown")
            context_blocks.append(f"[Source {i} — {filename}]\n{chunk['text']}")
            sources.append(
                {
                    "document_id": metadata.get("document_id"),
                    "original_filename": filename,
                    "chunk_text": chunk["text"][:300],
                    "score": chunk.get("distance"),
                }
            )

        context = "\n\n".join(context_blocks) if context_blocks else "No relevant documents found."

        history_text = ""
        if chat_history:
            lines = [f"{m['role'].upper()}: {m['content']}" for m in chat_history[-6:]]
            history_text = "Previous conversation:\n" + "\n".join(lines) + "\n\n"

        prompt = f"""{SYSTEM_INSTRUCTION}

{history_text}Context from knowledge base:
{context}

User question: {question}

Answer:"""

        answer = self._gemini_service.generate(prompt)
        return answer, sources
