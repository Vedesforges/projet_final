# Système de Gestion des Droits d'Administration - The Market

##  Résumé des modifications

### 1. Modèle AdminProfile (`market/models.py`)
-  Ajout d'un modèle `AdminProfile` pour identifier les administrateurs
-  Liaison OneToOne avec le modèle User de Django
-  Champ `is_admin` pour déterminer si l'utilisateur est admin
-  Synchronisation automatique des droits `is_staff` et `is_superuser` via la méthode `save()`

### 2. Vues Administrateur (`market/views.py`)
-  Fonction `is_admin_user()` pour vérifier le statut admin
-  Modification de `register_view()` pour créer automatiquement un profil admin
-  Modification de `login_view()` pour :
  - Assigner les droits aux administrateurs
  - Rediriger vers le tableau de bord admin pour les admins
  - Créer automatiquement un profil admin s'il n'existe pas

#### Nouvelles vues d'administration :
- `admin_dashboard_view()` - Tableau de bord avec statistiques
- `admin_products_view()` - Gestion des produits
- `admin_users_view()` - Gestion des utilisateurs et des droits
- `admin_categories_view()` - Visualisation des catégories
- `admin_messages_view()` - Gestion des messages
- `admin_toggle_product_availability()` - Activer/désactiver un produit
- `admin_delete_product()` - Supprimer un produit
- `admin_toggle_user_admin()` - Promouvoir/rétrograder un utilisateur

### 3. URLs (`market/urls.py`)
-  Routes admin ajoutées :
  - `/admin/tableau-bord/` - Dashboard
  - `/admin/produits/` - Gestion produits
  - `/admin/utilisateurs/` - Gestion utilisateurs
  - `/admin/categories/` - Gestion catégories
  - `/admin/messages/` - Gestion messages
  - Et routes supplémentaires pour les actions

### 4. Templates
-  `admin_dashboard.html` - Tableau de bord principal
-  `admin_products.html` - Gestion des produits
-  `admin_users.html` - Gestion des utilisateurs
-  `admin_categories.html` - Gestion des catégories
-  `admin_messages.html` - Gestion des messages
-  `admin_confirm_delete.html` - Confirmation de suppression
-  Modification de `base.html` pour ajouter le lien admin au menu

### 5. Admin Django (`market/admin.py`)
-  Enregistrement du modèle `AdminProfile` dans l'interface admin
-  Configuration de l'affichage dans la liste admin

### 6. Scripts Utilitaires
-  `create_admin.py` - Créer ou mettre à jour l'administrateur
-  `init_admin_profiles.py` - Initialiser les profils admin pour tous les utilisateurs
-  `seed.py` - Mise à jour pour initialiser les profils admin

### 7. Migrations (`market/migrations/0002_adminprofile.py`)
-  Migration pour créer la table `AdminProfile`

### 8. Documentation (`README.md`)
-  Section "Gestion des Droits d'Administration"
-  Instructions pour créer des administrateurs
-  Méthodes via script Python, Django shell et interface admin

---

##  Flux d'Authentification Admin

```
1. Utilisateur se connecte
   ↓
2. Vérification des identifiants
   ↓
3. AdminProfile créé automatiquement (s'il n'existe pas)
   ↓
4. Si is_admin = True:
   - is_staff = True
   - is_superuser = True
   ↓
5. Si admin → redirection vers /admin/tableau-bord/
   Si user normal → redirection vers home
```

---

##  Utilisation

### Créer un administrateur

```bash
# Méthode 1 : Script
python create_admin.py

# Méthode 2 : Django Shell
python manage.py shell
>>> from market.models import AdminProfile
>>> from django.contrib.auth.models import User
>>> user = User.objects.get(username='jean_marc')
>>> admin = AdminProfile.objects.get(user=user)
>>> admin.is_admin = True
>>> admin.save()

# Méthode 3 : Interface Django Admin
# Allez sur /admin/ → Profils Admin → Cochez "Est administrateur"
```

### Accès au tableau de bord

1. **Connexion :** admin / Admin1234!
2. **Redirection automatique :** /admin/tableau-bord/
3. **Lien dans le menu :** Menu profil (coin supérieur droit) → "Tableau de Bord Admin"
4. **Interface Django :** /admin/

---

##  Fonctionnalités Admin

### Tableau de Bord
- Statistiques en temps réel
- Récent produits, utilisateurs, messages
- Buttons de navigation rapides

### Gestion Produits
- Liste paginée de tous les produits
- Activation/désactivation
- Suppression avec confirmation

### Gestion Utilisateurs
- Liste de tous les utilisateurs
- Promotion/rétrogradation admin
- Visualisation des roles

### Gestion Catégories
- Liste de toutes les catégories
- Icônes Bootstrap
- Lien vers interface admin pour créer/modifier

### Gestion Messages
- Liste paginée des messages
- Statut de lecture (Lu/Non lu)
- Informations expéditeur/destinataire

---

##  Sécurité

-  Décorateur `@user_passes_test(is_admin_user)` sur toutes les vues admin
-  Synchronisation automatique des droits Django
-  Liens redirects vers login si non authentifié
-  Messages de confirmation pour actions critiques

---

##  Maintenance

### Initialiser tous les profils admin
```bash
python init_admin_profiles.py
```

### Réinitialiser les données
```bash
python manage.py migrate market zero  # Supprimer migrations
python manage.py migrate              # Réappliquer
python seed.py                        # Peupler base
```

### Vérifier l'état admin
```bash
python manage.py shell
>>> from market.models import AdminProfile
>>> AdminProfile.objects.filter(is_admin=True)
```

---

##  Prochaines améliorations possibles

- [ ] Logs d'activité admin
- [ ] Gestion des permissions granulaires
- [ ] Rôles (Modérateur, Éditeur, Admin)
- [ ] Audit trail pour actions sensibles
- [ ] Notifications emails pour admins
- [ ] Statistiques avancées et graphiques
- [ ] Export de données
- [ ] Filters avancés

---

**Version :** 1.0
**Date :** 2025
**État :** Opérationnel
