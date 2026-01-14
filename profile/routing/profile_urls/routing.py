from django.urls import path
from profile.view.profile_view import ProfileView

urlpatterns = [
    path("cprofile/", ProfileView.as_view()),
]
