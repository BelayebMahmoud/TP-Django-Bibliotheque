from django.contrib import admin

# Register your models here.

from .models import Emprunt, Livre


@admin.register(Livre)
class LivreAdmin(admin.ModelAdmin):
    list_display = ("titre", "auteur") 


@admin.register(Emprunt)
class EmpruntAdmin(admin.ModelAdmin):
    list_display = ("livre", "nom_emprunteur", "date_emprunt")
