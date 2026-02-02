from django.utils import timezone

from account.consumer.models import Consumer
from core.mixin.time_stamp_mixin import TimeStampMixin


class BaseRepository:
    model = None

    def get_by_id(self, id):
        if not self.model:
            raise ValueError("Model is not defined in repository")
        return self.model.objects.filter(id=id).first()

    def get_by_uid(self, uid):
        if not self.model:
            raise ValueError("Model is not defined in repository")
        return self.model.objects.filter(uid=uid).first()

    def create(self, **kwargs):
        if not self.model:
            raise ValueError("Model is not defined in repository")
        has_timestamp = TimeStampMixin in self.model.__mro__
        if has_timestamp:
            kwargs["created_at"] = timezone.now()
        return self.model.objects.create(**kwargs)

    def update(self, instance, **kwargs):
        for key, value in kwargs.items():
            setattr(instance, key, value)
        instance.save()
        return instance

    def delete(self, instance):
        instance.delete()

    def filter(self, *args, **kwargs):
        """
        Filter users with Q objects support
        """
        if args:
            return Consumer.objects.filter(*args, **kwargs)
        return Consumer.objects.filter(**kwargs)