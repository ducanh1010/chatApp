from rest_framework import exceptions
from rest_framework_simplejwt.tokens import RefreshToken
from core.backend.auth.auth_token.consumer_refresh_token import ConsumerRefreshToken


class BaseLoginService:
    repository = None

    def login(self, **request):
        """
        login request
        """
        username = request["username"]
        user = self.repository.filter(username=username).first()
        if not user:
            raise exceptions.AuthenticationFailed()

        if not user.check_password(request['password']):
            raise exceptions.AuthenticationFailed()

        refresh = ConsumerRefreshToken.for_user(user)
        access = refresh.access_token

        return {
            "access_token": str(access),
            "refresh_token": str(refresh),
            "exp": access.payload["exp"],
            "token_type": "Bearer"
        }