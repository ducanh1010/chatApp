from chatapp.consumers.models import Room


def get_or_create_friend_room(user1, user2):
    ids = sorted([user1.id, user2.id])
    room_name = f"{ids[0]}_{ids[1]}"

    room, created = Room.objects.get_or_create(
        name=f"chat_{room_name}",
        defaults={'slug': room_name}
    )
    return room
