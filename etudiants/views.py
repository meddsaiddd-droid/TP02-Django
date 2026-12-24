from django.http import HttpResponse
from django.shortcuts import render

from .models import Etudiant


def bonjour(request):
    nom = request.GET.get("nom", "Visiteur")
    return HttpResponse(f"Bonjour {nom} !", content_type="text/plain; charset=utf-8")


def liste_etudiants(request):
    etudiants = Etudiant.objects.all().order_by("nom", "prenom")
    return render(request, "etudiants/liste.html", {"etudiants": etudiants})
