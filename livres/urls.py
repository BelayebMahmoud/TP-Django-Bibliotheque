from django.urls import path

from . import views

app_name = "livres"

urlpatterns = [
    path("", views.liste_livres, name="liste_livres"),
    path("livre/<int:pk>/", views.detail_livre, name="detail_livre"),
    path("livre/<int:pk>/modifier/", views.update_livre, name="update_livre"),
    path("non-disponibles/", views.livres_non_disponibles, name="livres_non_disponibles"),
    path("livre/<int:pk>/emprunter/", views.emprunter_livre, name="emprunter_livre"),
    path("ajouter/", views.ajouter_livre, name="ajouter_livre"),
]