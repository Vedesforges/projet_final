#!/usr/bin/env python
"""
Script pour initialiser les profils admin pour tous les utilisateurs existants
Lancez avec : python init_admin_profiles.py
"""
import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'themarket.settings')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
django.setup()

from django.contrib.auth.models import User
from market.models import AdminProfile

print("🔐 Initialisation des profils administrateurs pour tous les utilisateurs...\n")

created_count = 0
updated_count = 0

for user in User.objects.all():
    admin_profile, created = AdminProfile.objects.get_or_create(user=user)
    
    # Synchroniser le statut admin avec is_superuser
    if admin_profile.is_admin != user.is_superuser:
        admin_profile.is_admin = user.is_superuser
        admin_profile.save()
        updated_count += 1
        status = "✏️  Mis à jour"
    else:
        status = "✅" if created else "⏭️  Existant"
    
    if created:
        created_count += 1
    
    role = "🔐 Admin" if admin_profile.is_admin else "👤 Utilisateur"
    print(f"  {status} : {user.username:<20} {role}")

print(f"\n📊 Résumé:")
print(f"  Profils créés : {created_count}")
print(f"  Profils mis à jour : {updated_count}")
print(f"  Total utilisateurs : {User.objects.count()}")
print(f"\n✨ Initialisation terminée !")
