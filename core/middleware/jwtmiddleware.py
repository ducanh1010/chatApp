import urllib.parse
from channels.db import database_sync_to_async
from django.conf import settings
from django.contrib.auth.models import AnonymousUser
from rest_framework_simplejwt.tokens import AccessToken
from account.consumer.models.consumer import Consumer

@database_sync_to_async

def get_user(user_id):
    try:
        return Consumer.objects.get(id=user_id)
    except Consumer.DoesNotExist:
        return AnonymousUser()

class JWTAuthMiddleware:
    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        query_string = scope.get("query_string", b"").decode()
        query_params = urllib.parse.parse_qs(query_string)
        token = query_params.get("token", [None])[0]

        if token:
            try:
                signing_key = settings.SIMPLE_JWT.get('SIGNING_KEY', settings.SECRET_KEY)
                access_token = AccessToken(token, verify=True)

                user_id = access_token["user_id"]
                scope["user"] = await get_user(user_id)
            except Exception as e:
                print(f"❌ Lỗi giải mã Token: {e}")
                scope["user"] = AnonymousUser()
        else:
            scope["user"] = AnonymousUser()

        return await self.app(scope, receive, send)