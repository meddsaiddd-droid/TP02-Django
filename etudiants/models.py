from django.db import models


class Etudiant(models.Model):
    matricule = models.CharField(max_length=20, unique=True)
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    filiere = models.CharField(max_length=120)
    date_inscription = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.matricule} - {self.nom}"
