from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .forme import SignUpForm

def home(request):
    if request.method == "POST":
        # verifier que la methode d'envoi est POST
        username = request.POST['username']
        password = request.POST['password']

        # Authentification de user
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, "Bien authentifié !!!")
            return redirect('home')
        else:
            messages.success(request, "Erreur d'authentification ...")
            return redirect('home')

    else:
        return render(request, 'home.html', {})


def logout_user(request):
    logout(request)
    messages.success(request, "Bien déconnecté ...")
    return redirect('home')


def register_user(request):
    if request.method == "POST":
        f = SignUpForm(request.POST)

        if f.is_valid():
            f.save()

            # authentification et connexion
            username = f.cleaned_data['username']
            password = f.cleaned_data['password1']
            
            user = authenticate(username=username, password=password)
            login(request, user)

            messages.success(request, 'bien inscrit')
            return redirect('home')

    else:
        f = SignUpForm()

    return render(request, 'register.html', {'form': f})