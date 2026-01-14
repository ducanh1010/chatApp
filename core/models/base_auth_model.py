from django.db import models
from django.contrib.auth.models import AbstractBaseUser
import bcrypt


class BaseAuth(AbstractBaseUser):
    uid = models.AutoField(primary_key=True)
    username = models.CharField(max_length=100, unique=True)
    password = models.CharField(max_length=255)
    email = models.EmailField(null=True, blank=True)
    is_expired = models.BooleanField(default=False)
    is_active = models.CharField(default="active", max_length=50)

    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)

    USERNAME_FIELD = 'username'

    class Meta:
        abstract = True

    def __str__(self):
        return self.username

    def check_password(self, raw_password):
        """
        @params raw_password:
        check  valid  password
        """
        return bcrypt.checkpw(
            raw_password.encode('utf-8'),
            self.password.encode('utf-8')
        )

    @property
    def is_authenticated(self):
        return True

    @property
    def is_anonymous(self):
        return False
