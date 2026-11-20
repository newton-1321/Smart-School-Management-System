from django.contrib.auth.forms import UserCreationForm
from .models import User

class AdminForm(UserCreationForm):
    class Meta:
        model = User
        fields = ('username',)

    def save(self, commit=True):
        user = super().save(commit = False)
        user.role = 'admin'
        if commit:
            user.save()
        return user

