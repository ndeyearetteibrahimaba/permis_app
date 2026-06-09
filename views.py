from django.http import HttpResponse

def home(request):
    return HttpResponse("Bonjour, ton projet Django fonctionne !")