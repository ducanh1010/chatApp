from rest_framework import exceptions
from core.utils.hash import hash_password


class BaseRegisterService:
    repository = None

    def register(self, **data):
        """
        Base register
        """
        if not self.repository:
            raise ValueError("Repository is not defined")

        username = data.get("username")
        password = data.get("password")

        if not username or not password:
            raise exceptions.ValidationError({
                "detail": "Username and password are required"
            })

        if self.repository.filter(username=username).exists():
            raise exceptions.ValidationError("Username already exists")

        data["password"] = hash_password(password)
        return self.repository.create(**data)
