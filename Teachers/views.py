from django.contrib import messages
from django.contrib.auth import get_user_model
from django.db import transaction
from django.shortcuts import redirect, render
from .forms import TeacherRegistrationForm
from .models import Teacher
from login.decorators import role_required

User = get_user_model()

@role_required("admin")
def register_teacher(request):
    print("HIT register_teacher | method:", request.method, "| POST:", dict(request.POST))
    if request.method == "POST":
        form = TeacherRegistrationForm(request.POST)
        if form.is_valid():
            with transaction.atomic():
                password = form.cleaned_data["password1"]
                email = form.cleaned_data.get("Email") or ""

                teacher = form.save(commit=False)
                teacher.save()

                user = User.objects.create_user(
                    username=teacher.Teacher_id,
                    email=email,
                    password=password,
                    first_name=teacher.First_name,
                    last_name=teacher.Last_name,
                    role="teacher",
                )
                teacher.user = user
                teacher.save(update_fields=["user"])

            messages.success(
                request,
                f"Account created! Username: {user.username} | Teacher ID: {teacher.Teacher_id}",
            )
            return redirect("teacher_registration")

        print("INVALID FORM:", form.errors.as_json())
        print("POST KEYS:", list(request.POST.keys()))
    else:
        form = TeacherRegistrationForm()

    return render(request, "Registration/teacher-registration.html", {"form": form})

@role_required("teacher")
def attendance(request):
    return render(request, "attendance.html")

@role_required("teacher")
def teacher_dashboard(request):
    return render(request, "dashboards/teacherdashboard.html")
