from django.urls import path

from account.consumer.view.consumer_login_view import ConsumerLoginAPIView
from account.consumer.view.consumer_register_view import ConsumerRegisterAPIView

urlpatterns = [
    path('consumer/register/', ConsumerRegisterAPIView.as_view()),
    path('consumer/login/', ConsumerLoginAPIView.as_view()),
]
