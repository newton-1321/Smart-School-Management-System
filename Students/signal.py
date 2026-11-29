from django.db.models.signals import post_delete
from django.dispatch import receiver
from .models import Student


@receiver(post_delete, sender=Student)
def delete_linked_user(sender, instance, **kwargs):
    if instance.user_id:
        instance.user.delete()   