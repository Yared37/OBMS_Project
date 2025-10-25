from django.shortcuts import render, redirect
from .forms import UserSignupform, UserUpdateForm
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_protect


def UserRegisteration(request):
    form = UserSignupform()
    if request.method == 'POST':
        form = UserSignupform(request.POST)
        if form.is_valid():
            form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'Account was created for {username}, You are now able to LogIn')
            return redirect('user-login')
    else:
        form = UserSignupform()
    context = {'form': form}
    return render(request, 'user/register.html', context)


@csrf_protect
def custom_logout(request):
    if request.method == "POST":
        logout(request)
        return redirect('landing')  
    else:
        return render(request, 'user/logout.html')