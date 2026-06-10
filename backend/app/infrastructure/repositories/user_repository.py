from sqlalchemy.orm import Session

from app.domain.entities.user import User
from app.domain.repositories.user_repository import UserRepository
from app.infrastructure.models.user import UserModel
from app.infrastructure.repositories.mappers import user_to_entity


class SQLAlchemyUserRepository(UserRepository):
    def __init__(self, db: Session) -> None:
        self._db = db

    def get_by_id(self, user_id: int) -> User | None:
        model = self._db.query(UserModel).filter(UserModel.id == user_id).first()
        return user_to_entity(model) if model else None

    def get_by_email(self, email: str) -> User | None:
        model = self._db.query(UserModel).filter(UserModel.email == email).first()
        return user_to_entity(model) if model else None

    def create(self, user: User) -> User:
        model = UserModel(
            email=user.email,
            hashed_password=user.hashed_password,
            full_name=user.full_name,
        )
        self._db.add(model)
        self._db.commit()
        self._db.refresh(model)
        return user_to_entity(model)
