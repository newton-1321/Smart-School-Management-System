from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path("login/", views.loginPage.as_view(), name='login'),
    path("superlogin/", views.superloginPage.as_view(), name = 'superlogin'),
    path('logout/', auth_views.LogoutView.as_view(next_page="login"), name = 'logout'),
    path('dashboard/', views.dashboard, name = 'dashboard'),
    path('admin_dashboard/', views.admin_dashboard, name = 'admin_dashboard'),
    path('teacher_dashboard/', views.student_dashboard, name = 'teacher_dashboard'),
    path('student_dashboard/', views.student_dashboard, name = 'student_dashboard'),
    path('superuser_dashboard/', views.superuser_dashboard, name = 'superuser_dashboard'),
    path('', views.home, name = 'home'),
    path('superuser-dashboard/add-admin/', views.add_admin, name='add_admin'),
    path('login/login-info/', views.login_info, name='login_info'),
    path('student_registration/', views.student_registration, name = 'student_registration'),
    path('teacher_registration/', views.teacher_registration, name = 'teacher_registration')
]
