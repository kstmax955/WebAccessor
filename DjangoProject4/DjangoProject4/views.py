from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login as auth_login


def home(request):
    return render(request, 'home.html')

def login(request):
    return render(request, 'auth_choice.html')

def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            auth_login(request, user)
            return redirect('project_list')
    else:
        form = UserCreationForm()

    return render(request, 'register.html', {"form": form})

def existing_user_login(request):
    attempts = request.session.get('failed_logins', 0)
    if attempts >= 3:

        request.session['failed_logins'] = 0
        return redirect('home')

    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            auth_login(request, form.get_user())
            request.session['failed_logins'] = 0
            return redirect('project_list')
        else:
            request.session['failed_logins'] = attempts + 1
    else:
        form = AuthenticationForm()

    return render(request, 'login_existing.html', {"form": form})

def faq(request):
    return render(request, 'faq.html')

