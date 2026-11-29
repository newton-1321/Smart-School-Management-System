from django.contrib import messages
from django.contrib.auth import get_user_model
from django.db import transaction
from django.shortcuts import redirect, render
from .forms import StudentRegistrationForm
from .models import Student
from login.decorators import role_required
from login.models import Subject

User = get_user_model()
subject = Subject.objects.all()

context = {
    'Subject': Subject,
}

@role_required("admin")
def register_student(request):

    if request.method == "POST":
        form = StudentRegistrationForm(request.POST)

        if form.is_valid():
            with transaction.atomic():

                password = form.cleaned_data["password1"]
                email = form.cleaned_data.get("Email") or ""

                student = form.save(commit=False)
                student.save()

                user = User.objects.create_user(
                    username=student.Student_id,
                    email=email,
                    password=password,
                    first_name=student.First_name,
                    last_name=student.Last_name,
                    role="student",
                )

                student.user = user
                student.save(update_fields=["user"])

                form.save_m2m()

            messages.success(
                request,
                f"Account created! Username: {user.username} | Student ID: {student.Student_id}",
            )

            return redirect("student_registration")

        print("INVALID FORM:", form.errors.as_json())

    else:
        form = StudentRegistrationForm()

    subjects = Subject.objects.all()

    return render(
        request,
        "Registration/student-registration.html",
        {
            "form": form,
            "subjects": subjects,
        }
    )

@role_required("student")
def student_dashboard(request):
    try:
        student = request.user.student

    except Student.DoesNotExist:
        messages.error(
            request,
            "Student profile not found. Please contact the administrator."
        )
        return redirect("login")

    context = {
        "student": student,

        # Temporary placeholder metrics
        "attendance_rate": "94%",
        "enrolled_courses_count": 6,
        "pending_assignments_count": 2,
        "gpa": "3.85",
    }

    return render(request, "dashboards/studentdashboard.html", context)
