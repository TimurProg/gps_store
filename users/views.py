from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate
from django.contrib.auth.views import LogoutView
from .forms import RegisterForm, LoginForm
from django.contrib.auth import logout
from django.views import View
from django.http import HttpResponseRedirect

def register_view(request):
    form = RegisterForm(request.POST or None)
    if form.is_valid():
        user = form.save(commit=False)
        user.set_password(form.cleaned_data['password'])
        user.save()
        login(request, user)
        return redirect('/')
    return render(request, 'users/register.html', {'form': form})

def login_view(request):
    form = LoginForm(request, data=request.POST or None)
    if form.is_valid():
        login(request, form.get_user())
        return redirect('/')
    return render(request, 'users/login.html', {'form': form})

class CustomLogoutView(View):
    def get(self, request):
        logout(request)
        return HttpResponseRedirect('/')
