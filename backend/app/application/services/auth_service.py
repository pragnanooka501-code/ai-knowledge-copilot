from app.application.schemas.auth import UserCreate, UserLogin, UserResponse
from app.core.security import create_access_token, get_password_hash, verify_password
from app.domain.entities.user import User
from app.domain.repositories.user_repository import UserRepository


class AuthService:
    def __init__(self, user_repository: UserRepository) -> None:
        self._user_repository = user_repository

    def signup(self, data: UserCreate) -> UserResponse:
        if self._user_repository.get_by_email(data.email):
            raise ValueError("Email already registered")

        user = User(
            id=None,
            email=data.email,
            hashed_password=get_password_hash(data.password),
            full_name=data.full_name,
        )
        created = self._user_repository.create(user)
        return UserResponse(
            id=created.id,
            email=created.email,
            full_name=created.full_name,
            created_at=created.created_at,
        )

    def login(self, data: UserLogin) -> str:
        user = self._user_repository.get_by_email(data.email)
        if not user or not verify_password(data.password, user.hashed_password):
            raise ValueError("Invalid email or password")
        return create_access_token(user.id)

    def get_user(self, user_id: int) -> UserResponse:
        user = self._user_repository.get_by_id(user_id)
        if not user:
            raise ValueError("User not found")
        return UserResponse(
            id=user.id,
            email=user.email,
            full_name=user.full_name,
            created_at=user.created_at,
        )
