from django.urls import path

from friendship.view.friend_view import SendFriendRequestView, AcceptFriendRequestView, RejectFriendRequestView, \
    FriendListView, FriendRequestsListView

urlpatterns = [
    path('request/send/', SendFriendRequestView.as_view()),
    path('request/accept/', AcceptFriendRequestView.as_view()),
    path('request/reject/', RejectFriendRequestView.as_view()),
    path('list/', FriendListView.as_view()),
    path('requests/', FriendRequestsListView.as_view()),
]