from django.urls import path

from account.consumer.view.consumer_login_view import ConsumerLoginAPIView
from account.consumer.view.consumer_register_view import ConsumerRegisterAPIView
from account.consumer.view.consumer_search_view import UserSearchView

urlpatterns = [
    path('consumer/register/', ConsumerRegisterAPIView.as_view()),
    path('consumer/login/', ConsumerLoginAPIView.as_view()),
    path('consumer/search/', UserSearchView.as_view()),
]
