from contextlib import AbstractContextManager
from typing import Callable

from sqlalchemy.orm import Session

from app.core.ecode import Error
from app.core.exceptions import ErrDatabaseError, ErrUserNotFound
from app.model import UserModel
from app.repository.base_repository import BaseRepository


class UserRepository(BaseRepository):
    def __init__(self, session_factory: Callable[..., AbstractContextManager[Session]]):
        self.session_factory = session_factory
        super().__init__(session_factory, UserModel)

    def get_by_username(self, username: str) -> tuple[UserModel | None, Error | None]:
        try:
            with self.session_factory() as session:
                user = session.query(self.model).filter(self.model.username == username).first()
                if user is None:
                    return None, Error(ErrUserNotFound.code, f"User with username '{username}' not found")
                return user, None
        except Exception as e:
            return None, Error(ErrDatabaseError.code, f"Database error: {str(e)}")

