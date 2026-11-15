from functools import wraps 
from django.core.exceptions import PermissionDenied

def is_super_user(user):
    return user.is_authenticated and user.is_superuser

def is_staff_admin(user):
    return user.is_authenticated and user.role == 'admin'

def is_super_user(user):
    return user.is_superuser