from django.db.models.signals import post_delete
from django.dispatch import receiver
from .models import Teacher


@receiver(post_delete, sender=Teacher)
def delete_linked_user(sender, instance, **kwargs):
    if instance.user_id:
        instance.user.delete()   