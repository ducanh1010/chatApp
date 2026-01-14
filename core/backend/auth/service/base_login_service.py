from rest_framework import exceptions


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
        return {
            "access_token": "skamnlksdnvjskdnv",
            "refresh_token": "jdnvjsdkvjsndvjksdn",
            "exp": "160",
        }