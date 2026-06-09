from django.db import models
from django.contrib.auth.models import User

class Question(models.Model):
    texte = models.TextField()
    option_a = models.CharField(max_length=300)
    option_b = models.CharField(max_length=300)
    option_c = models.CharField(max_length=300)
    option_d = models.CharField(max_length=300)
    bonne_reponse = models.CharField(max_length=1)  # 'a', 'b', 'c' ou 'd'

class SessionExamen(models.Model):
    candidat = models.ForeignKey(User, on_delete=models.CASCADE)
    date = models.DateTimeField(auto_now_add=True)
    score = models.IntegerField(default=0)
    termine = models.BooleanField(default=False)