from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.db import transaction
from core.backend.auth.serializers.requests.register_request import RegisterRequestSerializer


class BaseRegisterApiView(APIView):
    service = None
    serializer_class = RegisterRequestSerializer
    response_serializer_class = None

    def post(self, request):
        if not self.service:
            raise ValueError("Service is not defined")
        if not self.serializer_class:
            raise ValueError("Serializer is not defined")

        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        data.pop("confirm_password", None)

        try:
            with transaction.atomic():
                user = self.service.register(**data)
        except ValueError as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)

        return Response(
            self.response_serializer_class(user).data,
            status=status.HTTP_201_CREATED
        )
