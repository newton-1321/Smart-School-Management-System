from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path("login/", views.loginPage.as_view(), name='login'),
    path("superlogin/", views.superloginPage.as_view(), name = 'superlogin'),
    path('logout/', auth_views.LogoutView.as_view(), name = 'logout'),
    path('dashboard/', views.dashboard, name = 'dashboard'),
    path('admin_dashboard/', views.admin_dashboard, name = 'admin_dashboard'),
    path('teacher_dashboard/', views.student_dashboard, name = 'teacher_dashboard'),
    path('student_dashboard/', views.student_dashboard, name = 'student_dashboard'),
    path('superuser_dashboard/', views.superuser_dashboard, name = 'superuser_dashboard'),
    path('', views.home, name = 'home')
]
