from django.urls import path
from Teachers import views as teacher_views

urlpatterns = [
    path("teacher_registration/", teacher_views.register_teacher, name="teacher_registration"),
    path("attendance", teacher_views.attendance, name="mark_attendance"),
    path('teacher_dashboard/', teacher_views.teacher_dashboard, name = 'teacher_dashboard'),

]