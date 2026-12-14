from django.shortcuts import render


from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from .forms import EmpruntForm, LivreForm
from .models import Livre

# Create your views here.

# 1. Liste des livres disponibles
def liste_livres(request):
    livres = Livre.objects.filter(disponible=True)
    return render(request, "livres/liste_livres.html", {"livres": livres})


# 2. Détail d'un livre (via son ID)
def detail_livre(request, pk):
    livre = get_object_or_404(Livre, pk=pk)
    return render(request, "livres/detail_livre.html", {"livre": livre})


# 3. Modifier un livre existant
def update_livre(request, pk):
    livre = get_object_or_404(Livre, pk=pk)
    if request.method == "POST":
        form = LivreForm(request.POST, instance=livre)
        if form.is_valid():
            form.save()
            messages.success(request, "Livre modifié avec succès.")
            return redirect("livres:detail_livre", pk=livre.pk)
    else:
        form = LivreForm(instance=livre)
    return render(request, "livres/update_livre.html", {"form": form, "livre": livre})


# 4. Livres non disponibles
def livres_non_disponibles(request):
    livres = Livre.objects.filter(disponible=False)
    return render(request, "livres/livres_non_disponibles.html", {"livres": livres})


# 5. Emprunter un livre
def emprunter_livre(request, pk):
    livre = get_object_or_404(Livre, pk=pk)
    if not livre.disponible:
        messages.error(request, "Ce livre est déjà emprunté.")
        return redirect("livres:detail_livre", pk=livre.pk)

    if request.method == "POST":
        form = EmpruntForm(request.POST)
        if form.is_valid():
            emprunt = form.save(commit=False)
            emprunt.livre = livre          # on lie l'emprunt au livre
            emprunt.save()
            livre.disponible = False       # le livre n'est plus disponible
            livre.save()
            messages.success(request, f"« {livre.titre} » emprunté par {emprunt.nom_emprunteur}.")
            return redirect("livres:livres_non_disponibles")
    else:
        form = EmpruntForm()
    return render(request, "livres/emprunter_livre.html", {"form": form, "livre": livre})


# Étape 5 : Ajouter un livre
def ajouter_livre(request):
    if request.method == "POST":
        form = LivreForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Livre ajouté avec succès.")
            return redirect("livres:liste_livres")
    else:
        form = LivreForm()
    return render(request, "livres/ajouter_livre.html", {"form": form})