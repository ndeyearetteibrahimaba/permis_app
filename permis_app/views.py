from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from examen.models import Question, SessionExamen, Reponse
import random

def home(request):
    return render(request, 'index.html')

def connexion(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        user = authenticate(request, username=email, password=password)
        if user is not None:
            login(request, user)
            return redirect('tableau_de_bord')
        else:
            messages.error(request, 'Email ou mot de passe incorrect')
    return render(request, 'connexion_inscription/code.html')

def inscription(request):
    if request.method == 'POST':
        nom = request.POST.get('nom')
        prenom = request.POST.get('prenom')
        email = request.POST.get('email')
        password = request.POST.get('password')
        if User.objects.filter(username=email).exists():
            messages.error(request, 'Cet email est déjà utilisé')
        else:
            user = User.objects.create_user(username=email, email=email, password=password, first_name=prenom, last_name=nom)
            login(request, user)
            return redirect('tableau_de_bord')
    return render(request, 'connexion_inscription/code.html')

def tableau_de_bord(request):
    if not request.user.is_authenticated:
        return redirect('connexion')
    return render(request, 'tableau_de_bord_candidat/code.html')

def interface_examen(request):
    if not request.user.is_authenticated:
        return redirect('connexion')
    session = SessionExamen.objects.create(candidat=request.user)
    questions = list(Question.objects.all())
    random.shuffle(questions)
    questions = questions[:40]
    return render(request, 'interface_d_examen/code.html', {
        'questions': questions,
        'session': session,
    })

def resultats(request):
    if not request.user.is_authenticated:
        return redirect('connexion')
    return render(request, 'r_sultats_de_l_examen/code.html')

def deconnexion(request):
    logout(request)
    return redirect('home')