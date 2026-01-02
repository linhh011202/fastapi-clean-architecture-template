from app.repository import BaseRepository


class BaseService:
    def __init__(self, repository: BaseRepository) -> None:
        self._repository = repository
    