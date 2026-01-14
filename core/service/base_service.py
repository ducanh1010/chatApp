import bcrypt
from django.db import transaction

class BaseService:
    repository = None

    def __init__(self, repository=None):
        if repository:
            self.repository = repository
        if not self.repository:
            raise ValueError("Repository is not defined for this service")

        def register(self, **data):
            raw_password = data.pop("password")

            hashed_password = bcrypt.hashpw(
                raw_password.encode("utf-8"),
                bcrypt.gensalt()
            ).decode("utf-8")

            data["password"] = hashed_password
            return self.repository.create(**data)

    @transaction.atomic
    def create(self, **data):
        return self.repository.create(**data)

    @transaction.atomic
    def update(self, instance, **data):
        return self.repository.update(instance, **data)

    @transaction.atomic
    def delete(self, instance):
        return self.repository.delete(instance)

    def get_by_id(self, id):
        return self.repository.get_by_id(id)

    def get_by_uid(self, uid):
        return self.repository.get_by_uid(uid)
