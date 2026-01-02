from app.core.ecode import Error
from app.model import UserModel
from app.repository import UserRepository
from app.service.base_service import BaseService


class UserService(BaseService):
    def __init__(self, user_repository: UserRepository) -> None:
        self._user_repository = user_repository
        super().__init__(user_repository)

    def get_user_by_username(self, username: str) -> tuple[UserModel | None, Error | None]:
        return self._user_repository.get_by_username(username)