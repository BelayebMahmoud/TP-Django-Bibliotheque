from django.db import models

# Create your models here.

from datetime import date



class Livre(models.Model):
    titre = models.CharField(max_length=200)
    auteur = models.CharField(max_length=150)
    date_publication = models.DateField()
    disponible = models.BooleanField(default=True)

    def __str__(self):
        return self.titre


class Emprunt(models.Model):
    livre = models.ForeignKey(Livre, on_delete=models.CASCADE, related_name="emprunts")
    nom_emprunteur = models.CharField(max_length=150)
    date_emprunt = models.DateField(default=date.today)

    def __str__(self):
        return f"{self.livre.titre} - {self.nom_emprunteur}"
