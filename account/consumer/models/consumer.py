from core.enums.user_type import UserType
from core.mixin.soft_delete_mixin import SoftDeleteMixin
from core.mixin.time_stamp_mixin import TimeStampMixin
from core.models.base_auth_model import BaseAuth



class Consumer(BaseAuth,TimeStampMixin, SoftDeleteMixin):
    def get_scope(self):
        return UserType.CONSUMER.value

    def __str__(self):
        return self.username

    class Meta:
        db_table = 'account_consumer'
