from django.shortcuts import render, redirect
from django.contrib.auth.models import User, auth

# Create your views here.

def index(request):
    return render(request, 'login.html')

def login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = auth.authenticate(username=username,password=password)

        if user is not None:
            auth.login(request, user)
            return redirect('/waiting/')
        else:
            return render(request, 'login.html', {'message': 'Invalid credentials'})
    else:
        return render(request,'login.html')


def logout(request):
    auth.logout(request)
    return redirect('/')