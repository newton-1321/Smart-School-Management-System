from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    ROLE_CHOICE = [('admin', "ADMIN"), ('student', "STUDENT"), ("teacher", "TEACHER")]
    GENDER_CHOICE = [('female', 'FEMALE'), ('male', 'MALE')]
    role = models.CharField(max_length=10,  choices =ROLE_CHOICE, default = "student")

