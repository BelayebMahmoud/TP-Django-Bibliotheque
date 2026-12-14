# Bibliothèque — TP8 Django

Application Django de gestion de bibliothèque : ajout, consultation et modification de livres, et gestion des emprunts.

## Fonctionnalités

- Liste des livres disponibles et des livres empruntés
- Détail d'un livre avec l'historique de ses emprunts
- Ajout et modification d'un livre
- Emprunt d'un livre (le livre devient non disponible)
- Interface d'administration (titre et auteur affichés)
- Tests unitaires

## Installation

```bash
git clone https://github.com/BelayebMahmoud/TP-Django-Bibliotheque.git
cd TP-Django-Bibliotheque
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Linux / macOS
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser   # optionnel, pour /admin/
python manage.py runserver
```

Puis ouvrir http://127.0.0.1:8000/

## Tests

```bash
python manage.py test livres
```

## Pages

| URL | Page |
| --- | --- |
| `/` | Livres disponibles |
| `/livre/<id>/` | Détail d'un livre |
| `/livre/<id>/modifier/` | Modifier un livre |
| `/livre/<id>/emprunter/` | Emprunter un livre |
| `/non-disponibles/` | Livres empruntés |
| `/ajouter/` | Ajouter un livre |
| `/admin/` | Administration |

## Structure

```
bibliotheque/       # configuration du projet (settings, urls)
livres/             # application : models, views, forms, urls, admin, tests
livres/templates/   # gabarits (base.html + pages)
static/             # styles.css
```

## Technologies

Python 3, Django, SQLite
