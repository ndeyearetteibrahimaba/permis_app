from django.contrib import admin
from .models import Question, SessionExamen, Reponse

admin.site.register(Question)
admin.site.register(SessionExamen)
admin.site.register(Reponse)