from django.db import models


class SoftDeleteMixin(models.Model):
    is_deleted = models.BooleanField(default=False)
    deleted_at = models.DateTimeField(null=True, blank=True)


    class Meta:
        abstract = True

    def __str__(self):
        return self.is_deleted
