from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Question, SessionExamen, Reponse
import random

@login_required
def interface_examen(request):
    if request.method == 'POST':
        session_id = request.POST.get('session_id')
        question_id = request.POST.get('question_id')
        reponse_donnee = request.POST.get('reponse')

        session = SessionExamen.objects.get(id=session_id)
        question = Question.objects.get(id=question_id)

        est_correcte = reponse_donnee == question.bonne_reponse
        Reponse.objects.create(
            session=session,
            question=question,
            reponse_donnee=reponse_donnee,
            est_correcte=est_correcte
        )
        if est_correcte:
            session.score += 1
            session.save()

        return redirect('examen')

    # Créer une nouvelle session
    session = SessionExamen.objects.create(candidat=request.user)
    questions = list(Question.objects.all())
    random.shuffle(questions)
    questions = questions[:40]  # 40 questions max

    return render(request, 'interface_d_examen/code.html', {
        'questions': questions,
        'session': session,
    })