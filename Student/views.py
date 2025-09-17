from django.shortcuts import render, HttpResponse, redirect, get_object_or_404
from .forms import *
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.views.decorators.cache import cache_control, never_cache
from django.core.cache import cache
from django.views.decorators.http import require_POST
# Create your views here.

def index(request):
    # return HttpResponse("Hi there, let's start the work")
    student = {'name': 'Shifil', 'age': '23'}
    return render(request, 'index.html', {'student':student})
def redirect_home(request, *args, **kwargs):
    return redirect("home")
# helper function
def is_staff_or_superuser(user):
    return user.is_superuser or user.is_staff

@never_cache
# cache_control(no_cache=True, no_store=True, must_validate=True)
def login_view(request):
    if request.user.is_authenticated:
        if request.user.is_staff or request.user.is_superuser:
            return redirect('admin_dashboard')
        else:
            return redirect('home')
            
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate (request, username = username, password = password)


        if user is not None:
            login(request, user)
            if user.is_superuser or user.is_staff:
                return redirect('admin_dashboard')
            else:
                return redirect('home')
        else:
            messages.error(request, 'Invalid Credentials!')    
    return render(request, 'login.html')

@require_POST
@cache_control(no_cache=True, no_store=True, must_validate=True)
def logout_view(request):
    logout(request)
    messages.success(request, "You have logged out")
    return redirect('login')

def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        # form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Account created successfully!")
            return redirect('login')
        else:
            # print(form.errors)
            for field, error_list in form.errors.items():
                for error in error_list:
                    messages.error(request, f"{field}: {error}")
    else:
        form = RegisterForm()
    return render(request, 'registration.html', {'form': form})

@never_cache
# cache_control(no_cache=True, no_store=True, must_validate=True)
@login_required(login_url='login')
def home_view(request):
    messages.success(request, 'Logged in successfully!')
    return render(request, 'home.html')

def admin_view(request):
    return render(request, 'admin.html')

@never_cache
@login_required(login_url='login')
@user_passes_test(is_staff_or_superuser, login_url='home')
def admin_dashboard_view(request):
    # if not request.user.is_superuser and not request.user.is_staff:
    #     return redirect('home')
    query = request.GET.get('q')
    if query:
        users = User.objects.filter(username__icontains=query).order_by('username')
    else:
        users = User.objects.all().order_by('username')
    return render(request, 'admin_dashboard.html', {'user': users})


@login_required(login_url='login')
@user_passes_test(is_staff_or_superuser, login_url='home')
def edit_users_view(request, id):
    data = get_object_or_404(User, id=id)

    if request.method == 'POST':
        form =UserUpdateForm(request.POST, instance = data)
        if form.is_valid():
            form.save()
            messages.success(request, 'User updated successfully!')
            return redirect('admin_dashboard')
    else: 
        form = UserUpdateForm(instance = data)
    return render(request, 'edit_users.html', {'form' : form, 'data' : data})



@login_required(login_url='login')
@user_passes_test(is_staff_or_superuser, login_url='home')
def delete_users_view(request, id):
    data = get_object_or_404(User, id=id)

    if request.method == 'POST':
        username = data.username
        data.delete()
        messages.success(request, f"User {username} deleted.")
        return redirect('admin_dashboard')
    
    return render(request, 'delete_user.html', {'data' : data})



@login_required(login_url='login')
@user_passes_test(is_staff_or_superuser, login_url='home')
def user_details_view(request, id):
    user_data = get_object_or_404(User, id=id)

    # user = User.objects.data()
    return render(request, 'user_details.html', {'user': user_data})



# def add_student(request):

#     if request.method == 'POST':
#         form =NewstudentForm(request.POST)
#         if form.is_valid():
#             form.save()
#             return redirect('student_list')
#     else:
#         form = NewstudentForm()

#     return render(request, 'add_student.html',{'form' : form})

def add_student(request):

    if request.method == 'POST':
        form = NewstudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = NewstudentForm()
    return render(request, 'Student.html', {'form': form})



def new(request):
    person = {'name' : 'shifil', 'age' : 28}
    
    return render(request, 'sample.html', {'person': person})