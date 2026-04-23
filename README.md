# The Market — Marketplace Django

Une plateforme de vente en ligne pour acheter et vendre des produits de tout genre, conçue pour Haïti.


##  Installation rapide

### 1. Prérequis
- Python 3.10+
- pip

### 2. Créer un environnement virtuel

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3. Installer les dépendances

```bash
pip install -r requirements.txt
```

### 4. Appliquer les migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Peupler la base avec des données de démo

```bash
python seed.py
```

### 6. Lancer le serveur

```bash
python manage.py runserver
```

Ouvrez [http://127.0.0.1:8000](http://127.0.0.1:8000) dans votre navigateur.

---

##  Comptes de démonstration

| Rôle       | Nom d'utilisateur | Mot de passe  |
|------------|-------------------|---------------|
| Superadmin | `admin`           | `Admin1234!`  |
| Vendeur 1  | `jean_marc`       | `Pass1234!`   |
| Vendeur 2  | `marie_fl`        | `Pass1234!`   |
| Vendeur 3  | `pierre_d`        | `Pass1234!`   |

**Interface admin Django :** [http://127.0.0.1:8000/admin](http://127.0.0.1:8000/admin)


---

##  🔐 Gestion des Droits d'Administration

### Tableau de Bord Admin

Les administrateurs ont accès à un tableau de bord complet :
- **URL:** `http://127.0.0.1:8000/admin/tableau-bord/`
- Statistiques en temps réel
- Gestion des produits (activation/désactivation, suppression)
- Gestion des utilisateurs (promouvoir/rétrograder admin)
- Gestion des catégories
- Gestion des messages

### Créer un Administrateur

#### Méthode 1 : Utiliser le script Python

```bash
python create_admin.py
```

Cela créera ou mettra à jour l'utilisateur `admin` avec tous les droits d'administration.

#### Méthode 2 : Django Shell

```bash
python manage.py shell
>>> from django.contrib.auth.models import User
>>> from market.models import AdminProfile
>>> 
>>> # Créer un nouvel administrateur
>>> user = User.objects.create_superuser('newadmin', 'newadmin@example.com', 'password123')
>>> AdminProfile.objects.create(user=user, is_admin=True)
>>> 
>>> # Ou promouvoir un utilisateur existant
>>> user = User.objects.get(username='jean_marc')
>>> user.is_superuser = True
>>> user.is_staff = True
>>> user.save()
>>> admin_profile = AdminProfile.objects.get(user=user)
>>> admin_profile.is_admin = True
>>> admin_profile.save()
```

#### Méthode 3 : Interface Django Admin

1. Accédez à `/admin/`
2. Rendez-vous dans la section "Profils Admin"
3. Cochez la case "Est administrateur" pour un utilisateur
4. L'utilisateur se verra automatiquement attribuer les droits `is_staff` et `is_superuser`

### Accès Automatique au Tableau de Bord

Quand un administrateur se connecte :
- Il est redirigé vers `/admin/tableau-bord/` au lieu de la page d'accueil
- Les droits `is_staff` et `is_superuser` sont automatiquement attribués
- Il peut accéder à `/admin/` pour l'interface Django complète
- Un message de bienvenue spécial s'affiche

### Désactiver les Droits d'Administration

Pour rétrograder un administrateur en utilisateur normal :

```bash
python manage.py shell
>>> from django.contrib.auth.models import User
>>> from market.models import AdminProfile
>>> 
>>> user = User.objects.get(username='jean_marc')
>>> admin_profile = AdminProfile.objects.get(user=user)
>>> admin_profile.is_admin = False
>>> admin_profile.save()
```

---

##  Structure du Projet
