#!/usr/bin/env python
"""
Script de peuplement initial — The Market
Lancez avec : python seed.py
"""
import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'themarket.settings')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
django.setup()

from django.contrib.auth.models import User
from market.models import Category, Product, AdminProfile

# ── CATEGORIES ──────────────────────────────────────────────────────────────
CATEGORIES = [
    {"name": "Électronique",    "slug": "electronique",    "icon": "bi-phone"},
    {"name": "Vêtements",       "slug": "vetements",       "icon": "bi-bag"},
    {"name": "Maison & Jardin", "slug": "maison-jardin",   "icon": "bi-house"},
    {"name": "Véhicules",       "slug": "vehicules",       "icon": "bi-car-front"},
    {"name": "Sports & Loisirs","slug": "sports-loisirs",  "icon": "bi-bicycle"},
    {"name": "Alimentation",    "slug": "alimentation",    "icon": "bi-basket"},
    {"name": "Livres & Éducation","slug": "livres",        "icon": "bi-book"},
    {"name": "Beauté & Santé",  "slug": "beaute-sante",    "icon": "bi-heart-pulse"},
    {"name": "Services",        "slug": "services",        "icon": "bi-briefcase"},
    {"name": "Autres",          "slug": "autres",          "icon": "bi-grid"},
]

print("📦 Création des catégories...")
cats = {}
for c in CATEGORIES:
    obj, created = Category.objects.get_or_create(slug=c["slug"], defaults=c)
    cats[c["slug"]] = obj
    print(f"  {'✅ Créé' if created else '⏭️  Existant'} : {obj.name}")

# ── DEMO USERS ───────────────────────────────────────────────────────────────
USERS = [
    {"username": "admin",     "email": "admin@themarket.ht",   "password": "Admin1234!", "first_name": "Admin",   "last_name": "Market",    "is_staff": True, "is_superuser": True},
    {"username": "jean_marc", "email": "jean@example.com",     "password": "Pass1234!",  "first_name": "Jean",    "last_name": "Marc"},
    {"username": "marie_fl",  "email": "marie@example.com",    "password": "Pass1234!",  "first_name": "Marie",   "last_name": "Fleuriot"},
    {"username": "pierre_d",  "email": "pierre@example.com",   "password": "Pass1234!",  "first_name": "Pierre",  "last_name": "Dupont"},
]

print("\n👤 Création des utilisateurs...")
users = {}
for u in USERS:
    is_staff = u.pop("is_staff", False)
    is_superuser = u.pop("is_superuser", False)
    password = u.pop("password")
    obj, created = User.objects.get_or_create(username=u["username"], defaults=u)
    if created:
        obj.set_password(password)
        obj.is_staff = is_staff
        obj.is_superuser = is_superuser
        obj.save()
    users[u["username"]] = obj
    print(f"  {'✅ Créé' if created else '⏭️  Existant'} : {obj.username}")

# ── DEMO PRODUCTS ────────────────────────────────────────────────────────────
PRODUCTS = [
    {"title": "iPhone 13 Pro Max 256GB",        "price": 65000,  "condition": "like_new", "category": "electronique",  "seller": "jean_marc", "location": "Pétion-Ville",    "description": "iPhone 13 Pro Max en excellent état, sans rayures. Batterie à 92%. Vendu avec chargeur original et coque de protection.\n\nCouleur : Noir Sidéral\nStockage : 256 GB\nRéseau : 5G débloqué tous opérateurs"},
    {"title": "Samsung Galaxy S23 Ultra",        "price": 55000,  "condition": "new",      "category": "electronique",  "seller": "marie_fl",  "location": "Port-au-Prince",  "description": "Samsung Galaxy S23 Ultra neuf sous blister. Importé directement des États-Unis. Garantie constructeur incluse.\n\nCapacité : 256 GB\nRAM : 12 GB\nAppareil photo : 200 MP"},
    {"title": "Laptop Dell Inspiron 15",         "price": 45000,  "condition": "good",     "category": "electronique",  "seller": "pierre_d",  "location": "Delmas",          "description": "Ordinateur portable Dell Inspiron 15 en bon état. Idéal pour le travail et les études.\n\nProcesseur : Intel Core i5 11ème gen\nRAM : 8 GB\nSSD : 512 GB\nÉcran : 15.6 pouces Full HD"},
    {"title": "Télévision LG 55\" 4K Smart TV",  "price": 40000,  "condition": "new",      "category": "electronique",  "seller": "jean_marc", "location": "Carrefour",       "description": "Smart TV LG 55 pouces 4K UHD. Neufe dans la boîte avec tous les accessoires.\n\nRésolution : 4K Ultra HD\nOS : webOS\nConnexions : 3x HDMI, 2x USB, WiFi, Bluetooth"},
    {"title": "Moto Honda CB500F 2020",          "price": 280000, "condition": "good",     "category": "vehicules",     "seller": "pierre_d",  "location": "Pétion-Ville",    "description": "Moto Honda CB500F en bon état général. Entretien régulier, historique complet disponible.\n\nAnnée : 2020\nKilométrage : 18 000 km\nMoteur : 471cc bicylindre"},
    {"title": "Toyota Corolla 2019",             "price": 1800000,"condition": "good",     "category": "vehicules",     "seller": "marie_fl",  "location": "Port-au-Prince",  "description": "Toyota Corolla 2019 en excellent état. Véhicule régulier, dédouané, prêt à immatriculer.\n\nAnnée : 2019\nKilométrage : 45 000 km\nBoîte : Automatique\nCarburant : Essence"},
    {"title": "Canapé 3 places en cuir noir",    "price": 25000,  "condition": "good",     "category": "maison-jardin", "seller": "jean_marc", "location": "Delmas",          "description": "Beau canapé 3 places en cuir synthétique noir. Très bon état, peu utilisé. Légères traces d'usure sur l'accoudoir gauche.\n\nDimensions : 220 x 90 x 80 cm\nMatière : Cuir synthétique"},
    {"title": "Set de cuisine complet IKEA",     "price": 18000,  "condition": "like_new", "category": "maison-jardin", "seller": "marie_fl",  "location": "Pétion-Ville",    "description": "Set de cuisine IKEA complet : casseroles, poêles, ustensiles. Utilisé seulement 6 mois. Vendu car déménagement.\n\nInclus : 4 casseroles, 2 poêles, spatules, louches"},
    {"title": "Robe de soirée longue rouge",     "price": 4500,   "condition": "like_new", "category": "vetements",     "seller": "marie_fl",  "location": "Pétion-Ville",    "description": "Magnifique robe de soirée longue rouge. Portée une seule fois pour un mariage. Taille M.\n\nMatière : Satin\nTaille : M (38-40)\nLongueur : Robe longue (maxi)"},
    {"title": "Vélo de montagne 26 pouces",      "price": 12000,  "condition": "good",     "category": "sports-loisirs","seller": "pierre_d",  "location": "Carrefour",       "description": "Vélo VTT 26 pouces en bon état. Freins hydrauliques, 21 vitesses. Quelques égratignures mais fonctionne parfaitement.\n\n21 vitesses Shimano\nFreins hydrauliques\nFourche suspendue"},
    {"title": "Cours de français particuliers",  "price": 1500,   "condition": "new",      "category": "services",      "seller": "jean_marc", "location": "Port-au-Prince",  "description": "Professeur diplômé propose cours de français pour tous niveaux. Primaire, secondaire, adultes.\n\nTarif : 1500 HTG / heure\nLieu : À domicile ou en ligne\nDisponibilités : lun-ven 8h-18h"},
    {"title": "Pack livres scolaires Terminale", "price": 3500,   "condition": "good",     "category": "livres",        "seller": "marie_fl",  "location": "Delmas",          "description": "Pack complet de livres pour la classe de Terminale : Mathématiques, Physique, Français, Histoire-Géo.\n\n8 manuels scolaires\nQuelques annotations au crayon\nBon état général"},
]

print("\n🏷️  Création des produits...")
for p in PRODUCTS:
    seller = users[p.pop("seller")]
    cat = cats[p.pop("category")]
    price = p.pop("price")
    obj, created = Product.objects.get_or_create(
        title=p["title"],
        seller=seller,
        defaults={**p, "price": price, "category": cat, "seller": seller}
    )
    if created:
        obj.category = cat
        obj.save()
    print(f"  {'✅ Créé' if created else '⏭️  Existant'} : {obj.title}")

# ── INITIALISER LES PROFILS ADMIN ──────────────────────────────────────────
print("\n🔐 Initialisation des profils administrateurs...")
for username, user in users.items():
    admin_profile, created = AdminProfile.objects.get_or_create(user=user)
    is_admin = user.is_superuser
    if admin_profile.is_admin != is_admin:
        admin_profile.is_admin = is_admin
        admin_profile.save()
    print(f"  {'✅ Créé' if created else '⏭️  Existant'} : {user.username} - {'Admin' if admin_profile.is_admin else 'Utilisateur'}")

print("""
╔══════════════════════════════════════════════════════╗
║         ✅  Base de données peuplée avec succès !   ║
╠══════════════════════════════════════════════════════╣
║  🌐 Lancez le serveur : python manage.py runserver   ║
║  🔑 Admin : admin / Admin1234!                       ║
║  👤 User  : jean_marc / Pass1234!                   ║
║  🛡️  Admin Dashboard : /admin/tableau-bord/        ║
╚══════════════════════════════════════════════════════╝
""")
