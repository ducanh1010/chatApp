import uuid
from datetime import datetime
from typing import Dict, Optional

from partner.firebase.firebase_config import FirebaseApp


class MessageService:
    @staticmethod
    def send_to_path(
        path: str,
        content: str,
        metadata: Optional[Dict] = None,
        message_id: Optional[str] = None
    ):
        """
        Ghi message vào Firebase Realtime DB

        path ví dụ:
        /chats/room_1/messages
        """

        message_id = message_id or str(uuid.uuid4())

        message = {
            "content": content,
            "created_at": datetime.utcnow().isoformat() + "Z",
            "metadata": metadata or {}
        }

        full_path = f"{path}/{message_id}"

        return FirebaseApp.set_value(full_path, message)
