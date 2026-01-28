from rest_framework import exceptions
from account.consumer.repositories.consumer_repository import ConsumerRepository
from friendship.repositories.friend_repository import FriendshipRepository


class FriendshipService:
    friendship_repo = FriendshipRepository()
    user_repo = ConsumerRepository()

    def send_friend_request(self, requester, receiver_id):
        receiver = self.user_repo.filter(id=receiver_id).first()
        if not receiver:
            raise exceptions.NotFound("User not found")

        if requester.id == receiver_id:
            raise exceptions.ValidationError("Cannot send friend request to yourself")

        existing = self.friendship_repo.get_request(requester, receiver)
        if existing:
            if existing.status == 'accepted':
                raise exceptions.ValidationError("Already friends")
            elif existing.status == 'pending':
                raise exceptions.ValidationError("Friend request already sent")

        return self.friendship_repo.create_request(requester, receiver)

    def accept_friend_request(self, receiver, requester_id):
        requester = self.user_repo.filter(id=requester_id).first()
        if not requester:
            raise exceptions.NotFound("User not found")

        return self.friendship_repo.accept_request(requester, receiver)

    def reject_friend_request(self, receiver, requester_id):
        requester = self.user_repo.filter(id=requester_id).first()
        if not requester:
            raise exceptions.NotFound("User not found")

        return self.friendship_repo.reject_request(requester, receiver)

    def get_friends_list(self, user):
        friendships = self.friendship_repo.get_friends(user)
        friends = []

        for friendship in friendships:
            friend = friendship.receiver if friendship.requester == user else friendship.requester
            friends.append({
                'id': friend.id,
                'username': friend.username,
                'first_name': friend.first_name,
                'last_name': friend.last_name,
                'email': friend.email,
            })

        return friends

    def get_friend_requests(self, user):
        received = self.friendship_repo.get_pending_requests_received(user)
        sent = self.friendship_repo.get_pending_requests_sent(user)

        received_list = []
        for req in received:
            received_list.append({
                'id': req.requester.id,
                'username': req.requester.username,
                'first_name': req.requester.first_name,
                'last_name': req.requester.last_name,
                'email': req.requester.email,
            })

        sent_list = []
        for req in sent:
            sent_list.append({
                'id': req.receiver.id,
                'username': req.receiver.username,
                'first_name': req.receiver.first_name,
                'last_name': req.receiver.last_name,
                'email': req.receiver.email,
            })

        return {
            'received': received_list,
            'sent': sent_list
        }