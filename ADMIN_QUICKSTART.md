# 🚀 Guide de Démarrage - Système d'Administration The Market

## ⚡ Démarrage Rapide (5 minutes)

### 1. Activation de l'environnement virtuel
```bash
cd c:\Users\TDS\Downloads\themarket\themarket
venv\Scripts\activate
```

### 2. Application des migrations (si nécessaire)
```bash
python manage.py migrate
```

### 3. Création/Mise à jour de l'administrateur
```bash
python create_admin.py
```

### 4. Lancement du serveur
```bash
python manage.py runserver
```

### 5. Accès à l'application
-  **Accueil :** http://localhost:8000/
-  **Connexion Admin :** http://localhost:8000/login/
  - Identifiant : `admin`
  - Mot de passe : `Admin1234!`
-  **Tableau de bord admin :** http://localhost:8000/admin/tableau-bord/
-  **Django Admin :** http://localhost:8000/admin/

---

##  Comptes de Test

| Utilisateur | Mot de passe | Rôle |
|-------------|--------------|------|
| `admin`     | `Admin1234!` |  Admin |
| `jean_marc` | `Pass1234!`  |  Utilisateur |
| `marie_fl`  | `Pass1234!`  |  Utilisateur |
| `pierre_d`  | `Pass1234!`  |  Utilisateur |

---

##  Système d'Administration

### Qu'est-ce qu'un Administrateur ?

Un administrateur a les droits suivants :
-  Accès au tableau de bord admin complet
-  Gestion des produits (activation, suppression)
-  Gestion des utilisateurs (promotion/rétrogradation)
-  Gestion des catégories
-  Gestion des messages
-  Accès à l'interface Django `/admin/`

### Comment Créer un Administrateur ?

#### Méthode 1 : Script Python (Recommandé)
```bash
python create_admin.py
```

#### Méthode 2 : Django Admin Interface
1. Allez sur http://localhost:8000/admin/
2. Connexion avec admin / Admin1234!
3. Allez dans "Profils Admin"
4. Trouvez l'utilisateur à promouvoir
5. Cochez "Est administrateur"
6. Cliquez "Enregistrer"

#### Méthode 3 : Django Shell
```bash
python manage.py shell

>>> from django.contrib.auth.models import User
>>> from market.models import AdminProfile
>>> 
>>> # Obtenir l'utilisateur
>>> user = User.objects.get(username='jean_marc')
>>> 
>>> # Obtenir ou créer le profil
>>> admin = AdminProfile.objects.get_or_create(user=user)[0]
>>> 
>>> # Le marquer comme admin
>>> admin.is_admin = True
>>> admin.save()
```

---

##  Tableau de Bord Admin

Quand vous vous connectez en tant qu'admin, vous êtes redirigé vers le tableau de bord qui affiche :

### Statistiques
-  Total de produits
-  Total d'utilisateurs
-  Total de catégories
-  Total de messages
-  Produits disponibles
-  Produits indisponibles
-  Nombre d'administrateurs

### Sections Navigables
-  **Tableau de Bord** - Vue d'ensemble
-  **Produits** - Gérer les annonces
-  **Utilisateurs** - Gérer les utilisateurs et les droits
-  **Catégories** - Voir les catégories
-  **Messages** - Gérer la messagerie

---

##  Navigation Admin

### Menu Admin (Disponible dans le menu profil en haut à droite)

Quand connecté en tant qu'admin, vous verrez :
```
 Tableau de Bord Admin
───────────────────────
Mon profil
Mes annonces
───────────────────────
Déconnexion
```

### Raccourcis Directs
- `/admin/tableau-bord/` - Dashboard principal
- `/admin/produits/` - Gestion produits
- `/admin/utilisateurs/` - Gestion utilisateurs
- `/admin/categories/` - Gestion catégories
- `/admin/messages/` - Gestion messages
- `/admin/` - Interface Django complète

---

##  Exemples d'Utilisation

### 1. Promouvoir un utilisateur en admin
```bash
python manage.py shell

>>> from django.contrib.auth.models import User
>>> from market.models import AdminProfile
>>> user = User.objects.get(username='jean_marc')
>>> admin = AdminProfile.objects.get(user=user)
>>> admin.is_admin = True
>>> admin.save()
```

### 2. Rétrograder un admin en utilisateur
```bash
python manage.py shell

>>> from django.contrib.auth.models import User
>>> from market.models import AdminProfile
>>> user = User.objects.get(username='jean_marc')
>>> admin = AdminProfile.objects.get(user=user)
>>> admin.is_admin = False
>>> admin.save()
```

### 3. Voir tous les administrateurs
```bash
python manage.py shell

>>> from market.models import AdminProfile
>>> AdminProfile.objects.filter(is_admin=True).select_related('user')
```

---

##  Points Importants

1. **Synchronisation Automatique** : Quand un utilisateur est marqué comme admin via `AdminProfile`, ses droits Django (`is_staff`, `is_superuser`) sont automatiquement mis à jour.

2. **Création Automatique** : Un profil `AdminProfile` est créé automatiquement pour chaque utilisateur lors :
   - De l'inscription
   - De la première connexion

3. **Redirection Automatique** : Les administrateurs sont automatiquement redirigés vers `/admin/tableau-bord/` à la connexion.

4. **Sécurité** : Les vues d'administration vérifient le statut admin avant d'accorder l'accès.

---

##  Dépannage

### Je ne vois pas le lien "Tableau de Bord Admin"
-  Vérifiez que vous êtes connecté en tant qu'admin
-  Vérifiez que `is_superuser = True` dans la base de données
-  Réessayez après avoir rafraîchi la page

### Je ne peux pas me connecter
-  Vérifiez que le nom d'utilisateur et le mot de passe sont corrects
-  Réinitialisez l'admin : `python create_admin.py`
-  Vérifiez que la base de données est à jour : `python manage.py migrate`

### Le tableau de bord ne charge pas
-  Vérifiez que le serveur Django est en cours d'exécution
-  Vérifiez les logs pour les erreurs
-  Assurez-vous que `DEBUG = True` dans settings.py

---

##  Documentation Complète

Pour plus de détails, consultez :
- [`ADMIN_SYSTEM.md`](ADMIN_SYSTEM.md) - Architecture complète du système
- [`README.md`](README.md) - Général (installation, utilisation)


