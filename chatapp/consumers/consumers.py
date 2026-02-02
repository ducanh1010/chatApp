import json
from asgiref.sync import async_to_sync
from channels.generic.websocket import WebsocketConsumer

from account.consumer.models import Consumer
from friendship.repositories.friend_repository import FriendshipRepository



class ChatConsumer(WebsocketConsumer):
    def connect(self):
        self.room_name = self.scope["url_route"]["kwargs"]["room_name"]
        self.room_group_name = f"chat_{self.room_name}"

        self.user = self.scope["user"]
        if self.user.is_anonymous:
            self.close()
            return
        try:
            user_ids = self.room_name.split('_')
            if len(user_ids) == 2:
                other_user_id = user_ids[1] if user_ids[0] == str(self.user.id) else user_ids[0]
                other_user = Consumer.objects.filter(id=other_user_id).first()

                if not other_user:
                    self.close()
                    return

                friend_repo = FriendshipRepository()
                status = friend_repo.check_friendship_status(self.user, other_user)
                if status != 'friends':
                    self.close()
                    return
        except Exception as e:
            print(f"Error checked friends: {e}")
            self.close()
            return

        async_to_sync(self.channel_layer.group_add)(
            self.room_group_name, self.channel_name
        )
        # test connect
        # print("CONNECT CALLED")
        self.accept()

    def disconnect(self, close_code):
        async_to_sync(self.channel_layer.group_discard)(
            self.room_group_name, self.channel_name
        )

    def receive(self, text_data):
        text_data_json = json.loads(text_data)
        message = text_data_json["message"]


        async_to_sync(self.channel_layer.group_send)(
            self.room_group_name, {"type": "chat.message", "message": message, "username": self.user.username}
        )

    def chat_message(self, event):
        message = event["message"]

        self.send(text_data=json.dumps({"message": message, "username": event["username"]}))

