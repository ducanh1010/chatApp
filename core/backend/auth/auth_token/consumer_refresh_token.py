from rest_framework_simplejwt.tokens import RefreshToken
import uuid

from core.backend.auth.auth_token.consumer_access_token import ConsumerAccessToken


class ConsumerRefreshToken(RefreshToken):
    access_token_class = ConsumerAccessToken

    @classmethod
    def for_user(cls, user):
        token = super().for_user(user)

        token["user_id"] = user.id
        token["username"] = user.username
        token["email"] = user.email

        token["consumer"] = {
            "can_chat": True,
            "can_add_friend": True,
            "type": "chat_user"
        }
        token["session_id"] = str(uuid.uuid4())

        return token
