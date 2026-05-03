from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from .forms import *
from django.contrib.auth import login, authenticate, logout
from django.contrib import messages


# Create your views here.
def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            User.objects.create_user(
                username=data['user_name'],
                email=data['email'],
                first_name=data['fname'],
                last_name=data['lname'],
                password=data['password_2']
            )
            return redirect('blog:post_show')
    else:
        form = UserRegisterForm()
    return render(request, 'accounts/register.html', {'form': form})


def login_user(request):
    if request.method == 'POST':
        form = UserLoginForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            try:
                user = authenticate(request,
                                    username=User.objects.get(email=data['user']),
                                    password=data['password'])
            except:
                user = authenticate(request, username=data['user'], password=data['password'])
            if user is not None:
                login(request, user)

                return redirect('blog:post_show')
            else:
                messages.error(request,
                               'نام کاربری یا رمز عبور اشتباه است',
                               'danger')

    else:
        form = UserLoginForm()
    return render(request, 'accounts/login.html', {'form': form})


def logout_user(request):
    logout(request)
    messages.success(request, 'به امید دیدار', 'info')
    return redirect('blog:post_show')
