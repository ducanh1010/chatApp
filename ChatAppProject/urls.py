"""
URL configuration for ChatAppProject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.urls import path, include

from account.consumer.view.consumer_search_view import UserSearchView
from core.view.home_view import home

urlpatterns = [
        path('', home),
        path('admin/', admin.site.urls),
        path('api/', include('account.consumer.routing.user_urls.routing')),
        path("api/profile/", include("profile.routing.profile_urls.routing")),
        path('api/friends/', include('friendship.routing.fr_urls.routing')),
]
