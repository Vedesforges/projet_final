#!/usr/bin/env python
"""
Script pour créer un utilisateur administrateur
Lancez avec : python create_admin.py
"""
import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'themarket.settings')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
django.setup()

from django.contrib.auth.models import User
from market.models import AdminProfile

def create_admin(username="admin", email="admin@themarket.ht", password="Admin1234!"):
    """Crée ou met à jour un utilisateur administrateur"""
    
    print(f"🔐 Création/Mise à jour de l'administrateur '{username}'...\n")
    
    try:
        user = User.objects.get(username=username)
        created = False
        print(f"✏️  Utilisateur existant trouvé : {user.username}")
    except User.DoesNotExist:
        user = User.objects.create_user(username=username, email=email)
        created = True
        print(f"✅ Utilisateur créé : {user.username}")
    
    # Mettre à jour les informations
    user.email = email
    user.first_name = "Admin"
    user.last_name = "Market"
    user.is_staff = True
    user.is_superuser = True
    user.set_password(password)
    user.save()
    
    # Créer ou mettre à jour le profil admin
    admin_profile, profile_created = AdminProfile.objects.get_or_create(user=user)
    admin_profile.is_admin = True
    admin_profile.save()
    
    print(f"✅ Droits d'administration accordés")
    print(f"{'✅ Profil admin créé' if profile_created else '✏️  Profil admin mis à jour'}")
    
    print(f"""
╔════════════════════════════════════════════════════════╗
║         ✅  Administrateur créé avec succès !        ║
╠════════════════════════════════════════════════════════╣
║  Identifiants de connexion:                           ║
║  📧 Email    : {email:<38} ║
║  👤 Nom d'utilisateur : {username:<30} ║
║  🔑 Mot de passe : {password:<34} ║
║                                                        ║
║  📍 Accès à l'interface admin:                         ║
║     • Django Admin : /admin/                          ║
║     • Tableau de bord : /admin/tableau-bord/          ║
╚════════════════════════════════════════════════════════╝
""")

if __name__ == "__main__":
    # Vous pouvez changer les identifiants ici
    create_admin()
