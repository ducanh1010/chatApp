from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from core.backend.auth.serializers.requests.login_request import LoginRequestSerializer
from core.backend.auth.service.base_login_service import BaseLoginService


class BaseLoginAPIView(APIView):
    service = BaseLoginService()
    serializer_class = LoginRequestSerializer

    def post(self, request):
        if not self.service:
            raise ValueError("Service is not defined")
        if not self.serializer_class:
            raise ValueError("Serializer is not defined")

        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)

        tokens = self.service.login(**serializer.validated_data)

        return Response(tokens, status=status.HTTP_200_OK)
