from functools import wraps
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect
from django.core.exceptions import PermissionDenied

def role_required(*roles):
    def decorator(func):
        @wraps(func)
        @login_required
        def wrapper(request, *args, **kwargs):
            if request.user.role not in roles:
                return redirect("login")
            return func(request, *args, **kwargs)
        return wrapper
    return decorator

def superuser_required():
    def decorator(func):
        @wraps(func)
        @login_required
        def wrapper(request, *args, **kwargs):
            if not request.user.is_superuser:
                raise PermissionDenied
            return func(request, *args, **kwargs)
        return wrapper
    return decorator

def not_logged_required(url):
    def decorator(func):
        @wraps(func)
        def wrapped_view(request, *args, **kwargs):
            if not request.user.is_authenticated:
                return redirect(url)
            return func(request, *args, **kwargs)
        return wrapped_view
    return decorator

