from django.db import models
from django.contrib.auth.models import User

class Question(models.Model):
    texte = models.TextField()
    option_a = models.CharField(max_length=300)
    option_b = models.CharField(max_length=300)
    option_c = models.CharField(max_length=300)
    option_d = models.CharField(max_length=300)
    bonne_reponse = models.CharField(max_length=1)  # 'a', 'b', 'c' ou 'd'
    image = models.ImageField(upload_to='questions/', blank=True, null=True)

    def __str__(self):
        return self.texte[:50]

class SessionExamen(models.Model):
    candidat = models.ForeignKey(User, on_delete=models.CASCADE)
    date = models.DateTimeField(auto_now_add=True)
    score = models.IntegerField(default=0)
    termine = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.candidat.username} - {self.date.strftime('%d/%m/%Y')}"

class Reponse(models.Model):
    session = models.ForeignKey(SessionExamen, on_delete=models.CASCADE)
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    reponse_donnee = models.CharField(max_length=1)
    est_correcte = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.session} - Q{self.question.id}"