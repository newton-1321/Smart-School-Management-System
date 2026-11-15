from django.contrib.auth import views as auth_views
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from .decorators import role_required, superuser_required
from login.models import User



class loginPage(auth_views.LoginView):
    template_name = 'login/login.html'

class superloginPage(auth_views.LoginView):
    template_name = 'admin/login.html'

@login_required
def dashboard(request):
    if request.user.is_superuser:
        return redirect('superuser_dashboard')
    elif request.user.role == 'admin':
        return redirect('admin_dashboard')
    elif request.user.role == 'student':
        return redirect('student_dashboard')
    else:
        return redirect('teacher_dashboard')


@role_required('admin')
def admin_dashboard(request):
    return render(request, 'dashboards/admin.html')

@role_required('student')
def student_dashboard(request):
    return render(request, 'dashboards/student.html')

@role_required('teacher')
def teacher_dashboard(request):
    return render(request, 'dashboards/teacher.html')


def superuser_dashboard(request):
    if request.user.is_superuser:
        admins = User.objects.filter(role = 'admin').order_by('username')
        return render(request, 'dashboards/superdashboard.html', {'admins': admins})
    else:
        return redirect('login')


def home(request):
    if request.user.is_authenticated:
        return redirect("dashboard")
    else:
        return redirect("login")
