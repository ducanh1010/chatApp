from account.consumer.models.consumer import Consumer
from core.repositories.base_repository import BaseRepository


class ConsumerRepository(BaseRepository):
    model = Consumer