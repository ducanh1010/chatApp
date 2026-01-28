from django.db.models import Q
from friendship.models.friend_models import Friendship


class FriendshipRepository:
    repository = Friendship
    def create_request(self, requester, receiver):
        return Friendship.objects.create(
            requester=requester,
            receiver=receiver,
            status='pending'
        )

    def get_request(self, requester, receiver):
        return Friendship.objects.filter(
            Q(requester=requester, receiver=receiver) |
            Q(requester=receiver, receiver=requester)
        ).first()

    def accept_request(self, requester, receiver):
        friendship = Friendship.objects.get(
            requester=requester,
            receiver=receiver,
            status='pending'
        )
        friendship.status = 'accepted'
        friendship.save()
        return friendship

    def reject_request(self, requester, receiver):
        friendship = Friendship.objects.get(
            requester=requester,
            receiver=receiver,
            status='pending'
        )
        friendship.status = 'rejected'
        friendship.save()
        return friendship

    def get_friends(self, user):
        return Friendship.objects.filter(
            Q(requester=user, status='accepted') |
            Q(receiver=user, status='accepted')
        )

    def get_pending_requests_received(self, user):
        return Friendship.objects.filter(
            receiver=user,
            status='pending'
        )

    def get_pending_requests_sent(self, user):
        return Friendship.objects.filter(
            requester=user,
            status='pending'
        )

    def check_friendship_status(self, user1, user2):
        friendship = Friendship.objects.filter(
            Q(requester=user1, receiver=user2) |
            Q(requester=user2, receiver=user1)
        ).first()

        if not friendship:
            return 'none'
        if friendship.status == 'accepted':
            return 'friends'
        elif friendship.status == 'pending':
            if friendship.requester == user1:
                return 'pending_sent'
            else:
                return 'pending_received'

        return 'none'