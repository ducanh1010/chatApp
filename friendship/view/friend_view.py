from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated

from friendship.serializers.friend_serializer import SendFriendRequestSerializer
from friendship.service.friend_service import FriendshipService


class SendFriendRequestView(APIView):
    permission_classes = [IsAuthenticated]
    service = FriendshipService()

    def post(self, request):
        serializer = SendFriendRequestSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        self.service.send_friend_request(
            request.user,
            serializer.validated_data['user_id']
        )
        return Response(
            {'message': 'Friend request sent'},
            status=status.HTTP_201_CREATED
        )


class AcceptFriendRequestView(APIView):
    permission_classes = [IsAuthenticated]
    service = FriendshipService()

    def post(self, request):
        serializer = SendFriendRequestSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        self.service.accept_friend_request(
            request.user,
            serializer.validated_data['user_id']
        )
        return Response({'message': 'Friend request accepted'})


class RejectFriendRequestView(APIView):
    permission_classes = [IsAuthenticated]
    service = FriendshipService()

    def post(self, request):
        serializer = SendFriendRequestSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        self.service.reject_friend_request(
            request.user,
            serializer.validated_data['user_id']
        )
        return Response({'message': 'Friend request rejected'})


class FriendListView(APIView):
    permission_classes = [IsAuthenticated]
    service = FriendshipService()

    def get(self, request):
        friends = self.service.get_friends_list(request.user)
        return Response({'friends': friends})


class FriendRequestsListView(APIView):
    permission_classes = [IsAuthenticated]
    service = FriendshipService()

    def get(self, request):
        requests = self.service.get_friend_requests(request.user)
        return Response(requests)