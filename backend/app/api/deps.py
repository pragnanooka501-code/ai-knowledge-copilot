from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from app.application.services.auth_service import AuthService
from app.application.services.chat_service import ChatService
from app.application.services.document_service import DocumentService
from app.application.services.ingestion_service import IngestionService
from app.application.services.rag_service import RAGService
from app.core.database import get_db
from app.core.security import decode_access_token
from app.infrastructure.embeddings.embedding_service import get_embedding_service
from app.infrastructure.llm.gemini_service import get_gemini_service
from app.infrastructure.repositories.conversation_repository import SQLAlchemyConversationRepository
from app.infrastructure.repositories.document_repository import SQLAlchemyDocumentRepository
from app.infrastructure.repositories.message_repository import SQLAlchemyMessageRepository
from app.infrastructure.repositories.user_repository import SQLAlchemyUserRepository
from app.infrastructure.vector.chroma_store import get_chroma_store

security = HTTPBearer()


def get_auth_service(db: Session = Depends(get_db)) -> AuthService:
    return AuthService(SQLAlchemyUserRepository(db))


def get_document_service(db: Session = Depends(get_db)) -> DocumentService:
    return DocumentService(SQLAlchemyDocumentRepository(db), get_chroma_store())


def get_ingestion_service(db: Session = Depends(get_db)) -> IngestionService:
    return IngestionService(
        SQLAlchemyDocumentRepository(db),
        get_chroma_store(),
        get_embedding_service(),
    )


def get_rag_service() -> RAGService:
    return RAGService(get_chroma_store(), get_embedding_service(), get_gemini_service())


def get_chat_service(db: Session = Depends(get_db)) -> ChatService:
    return ChatService(
        SQLAlchemyConversationRepository(db),
        SQLAlchemyMessageRepository(db),
        get_rag_service(),
    )


def get_current_user_id(
    credentials: HTTPAuthorizationCredentials = Depends(security),
) -> int:
    user_id = decode_access_token(credentials.credentials)
    if not user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return int(user_id)
