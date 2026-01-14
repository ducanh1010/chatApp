from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from account.consumer.serializers.consumer_login_serializer import ConsumerLoginSerializer
from account.consumer.serializers.consumer_serializer import ConsumerSerializer
from account.consumer.service.consumer_service import ConsumerService
from core.backend.auth.serializers.requests.login_request import LoginRequestSerializer
from core.backend.auth.view.base_login_view import BaseLoginAPIView


class ConsumerLoginAPIView(BaseLoginAPIView):
    service = ConsumerService()

    def post(self, request):
        serializer = LoginRequestSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        tokens = self.service.login(**serializer.validated_data)

        return Response(
            ConsumerLoginSerializer(tokens).data,
            status=status.HTTP_200_OK
        )
