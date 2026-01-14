from rest_framework import exceptions

from core.backend.auth.service.base_login_service import BaseLoginService
from core.backend.auth.service.base_register_service import BaseRegisterService
from core.service.base_service import BaseService
from core.utils.hash import hash_password, check_password
from account.consumer.repositories.consumer_repository import ConsumerRepository


class ConsumerService(BaseService, BaseLoginService, BaseRegisterService):
    repository = ConsumerRepository()

