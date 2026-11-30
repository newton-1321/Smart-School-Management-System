
import os

from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model

User = get_user_model()


class Command(BaseCommand):
    help = "Create the initial admin account"

    def handle(self, *args, **kwargs):
        username = os.getenv("ADMIN_USERNAME")
        password = os.getenv("ADMIN_PASSWORD")

        if not username or not password:
            self.stdout.write("Admin credentials are not configured.")
            return

        if User.objects.filter(username=username).exists():
            self.stdout.write("Admin account already exists.")
            return

        User.objects.create_superuser(
            username=username,
            password=password,
            role="admin"
        )

        self.stdout.write("Admin account created successfully.")
