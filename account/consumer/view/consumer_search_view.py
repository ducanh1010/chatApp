from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db.models import Q

from account.consumer.repositories.consumer_repository import ConsumerRepository
from friendship.repositories.friend_repository import FriendshipRepository


class UserSearchView(APIView):
    permission_classes = [IsAuthenticated]
    user_repo = ConsumerRepository()
    friendship_repo = FriendshipRepository()

    def get(self, request):
        query = request.GET.get('q', '')

        if not query:
            return Response({'users': []})

        users = self.user_repo.filter(
            Q(username__icontains=query) |
            Q(first_name__icontains=query) |
            Q(last_name__icontains=query)
        ).exclude(id=request.user.id)[:20]

        results = []
        for user in users:
            friendship_status = self.friendship_repo.check_friendship_status(
                request.user,
                user
            )

            results.append({
                'id': user.id,
                'username': user.username,
                'email': user.email,
                'first_name': user.first_name,
                'last_name': user.last_name,
                'friendship_status': friendship_status
            })

        return Response({'users': results})