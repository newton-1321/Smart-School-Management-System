from django.contrib.auth import views as auth_views
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from .decorators import role_required, superuser_required, not_logged_required
from login.models import User
from django.contrib import messages
from .forms import AdminForm
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import authenticate, login
from urllib.parse import urlencode

class loginPage(auth_views.LoginView):
    template_name = 'login/login.html'

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect('dashboard')

        if 'role' not in request.GET:
            query = request.GET.copy()
            query['role'] = 'student'
            return redirect(f"{request.path}?{urlencode(query)}")
        
        return super().dispatch(request, *args, **kwargs)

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
    return render(request, 'dashboards/admindashboard.html')

@role_required('student')
def student_dashboard(request):
    return render(request, 'dashboards/studentdashboard.html')

@role_required('teacher')
def teacher_dashboard(request):
    return render(request, 'dashboards/teacherdashboard.html')


def superuser_dashboard(request):
    if request.user.is_superuser:
        admins = User.objects.filter(role = 'admin').order_by('username')
        return render(request, 'dashboards/superdashboard.html', {'admins': admins})
    else:
        return redirect('superlogin')


def home(request):
    if request.user.is_authenticated:
        return redirect("dashboard")
    else:
        return redirect("login")

def add_admin(request):
    if request.user.is_superuser:
        if request.method == "POST":
            form = AdminForm(request.POST)
            if form.is_valid():
                form.save()
                messages.success(request, 'New admin created.')

            else:
                for errors in form.errors.values():
                    for error in errors:
                        messages.error(request, error)
        return redirect('superuser_dashboard')


def login_info(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    if request.method == "POST": 
        username = request.POST.get('username')
        password = request.POST.get('password')
        role = request.GET.get('role')
        user = authenticate(request, username=username, password=password)
        if user is None:
            print("wrong uesrname or password")
            return redirect('login')
        else:
            if user.role == role:
                login(request, user)
                if request.POST.get('remember'):
                    request.session.set_expiry(60 * 60 * 24 * 14)
                else:
                    request.session.set_expiry(0)
                return redirect('dashboard')
            else:
                print("not an admin")
                return redirect('login')

@role_required('admin')
def student_registration(request):
    return render(request, 'Registration/student-registration.html')

@role_required('admin')
def teacher_registration(request):
    return render(request, 'Registration/teacher-registration.html')