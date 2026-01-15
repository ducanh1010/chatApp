from django.db.models.signals import post_save
from django.dispatch import receiver
from .models.profile import Profile
from account.consumer.models.consumer import Consumer

@receiver(post_save, sender=Consumer)
def create_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)
