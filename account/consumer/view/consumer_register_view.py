from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from account.consumer.serializers.consumer_serializer import ConsumerSerializer
from account.consumer.service.consumer_service import ConsumerService
from core.backend.auth.serializers.requests.register_request import RegisterRequestSerializer
from core.backend.auth.view.base_register_view import BaseRegisterApiView


class ConsumerRegisterAPIView(BaseRegisterApiView):
    response_serializer_class = ConsumerSerializer
    serializer_class = RegisterRequestSerializer
    service = ConsumerService()

