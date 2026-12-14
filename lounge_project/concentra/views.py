from django.conf import settings
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_POST


def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    error = ''
    if request.method == 'POST':
        uname = request.POST.get('username', '')
        pwd = request.POST.get('password', '')
        user = authenticate(request, username=uname, password=pwd)
        if user is not None:
            login(request, user)
            return redirect(settings.LOGIN_REDIRECT_URL)
        error = 'Wrong username or password.'

    return render(request, 'login.html', {'error': error})


@never_cache
@login_required
def dashboard(request):
    return render(request, 'dashboard.html')


@require_POST
def logout_view(request):
    logout(request)
    return redirect('logged_out')


def logged_out(request):
    return render(request, 'logged_out.html')