from django import forms
from .models import Student


class StudentRegistrationForm(forms.ModelForm):
    password1 = forms.CharField(widget=forms.PasswordInput)
    password2 = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = Student
        fields = [
            "First_name",
            "Last_name",
            "Gender",
            "Phone",
            "Email",
            "Father_name",
            "Mother_name",
            "Subject"

            
        ]
        widgets = {
            "Subject": forms.CheckboxSelectMultiple(),
        }

    def clean(self):
        cleaned_data = super().clean()
        password1 = cleaned_data.get("password1")
        password2 = cleaned_data.get("password2")
        if password1 and password2 and password1 != password2:
            self.add_error("password2", "Passwords do not match.")
        return cleaned_data