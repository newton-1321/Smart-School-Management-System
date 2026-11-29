from django.urls import path
from Students import views as student_views

urlpatterns = [
    path("student_registration/", student_views.register_student, name="student_registration"),
    path('student_dashboard/', student_views.student_dashboard, name = 'student_dashboard'),
]