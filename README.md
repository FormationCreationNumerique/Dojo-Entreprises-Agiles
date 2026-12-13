<div align="center">

<img src="https://dojoentreprisesagiles.fr/static/img/logoDojoFonce.png" alt="Logo Dojo Entreprises Agiles" width="180">

# Dojo Entreprises Agiles

**Le site des rencontres entre entrepreneurs de Lozère : gratuites, ouvertes, basées sur le bon sens et le partage d'expérience.**

[![Site en ligne](https://img.shields.io/badge/site-dojoentreprisesagiles.fr-2c3e50?style=for-the-badge)](https://dojoentreprisesagiles.fr/)

![Python](https://img.shields.io/badge/Python-2.7-3776AB?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-1.9.6-092E20?logo=django&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-GeoDjango-4479A1?logo=mysql&logoColor=white)
![Bootstrap](https://img.shields.io/badge/Bootstrap-3.3-7952B3?logo=bootstrap&logoColor=white)
![Licence](https://img.shields.io/badge/licence-MIT-green)

[Le site](https://dojoentreprisesagiles.fr/) ·
[Installation](#-installation) ·
[Architecture](#-architecture) ·
[Sécurité](#-sécurité--à-lire-avant-de-publier) ·
[Déploiement](#-déploiement)

</div>

---

## À propos

À l'image des BarCamp et des Agile Tour, le **Dojo Entreprises Agiles** organise des rencontres autour de thématiques et d'ateliers pour progresser ensemble sur les pratiques business. Comme dans un dojo sportif, on se retrouve régulièrement, dans des lieux ouverts au public, pour échanger et mesurer l'évolution de nos environnements professionnels.

| | |
|---|---|
| 📍 **Situé en Lozère** | rencontres à Mende et alentours |
| 🆓 **Gratuit** | aucune cotisation |
| 🤝 **Bon sens et partage** | retours d'expérience entre pairs |

Ce dépôt contient le code source du site web : présentation des rencontres, annuaire des membres, comptes utilisateurs, inscriptions aux événements et vote sur les sujets à traiter.

## Fonctionnalités

| Page | Adresse | Description |
|---|---|---|
| 🏠 Accueil | `/` | Prochaine et dernière rencontre, membres mis en avant |
| 💡 Solutions d'entrepreneur | `/solutions-entrepreneur` | Historique des rencontres, comptes rendus, classés par tags |
| 🗳️ Problématiques d'entrepreneur | `/problematiques-entrepreneur/` | Sujets proposés par catégorie, avec vote pour / contre |
| 👥 Membres | `/membre` | Annuaire des entrepreneurs (activité, site web, photo) avec géolocalisation |
| ✍️ Inscription à une rencontre | `/event/<id>/inscription` | Réservé aux utilisateurs connectés |
| 👤 Mon compte | `/accounts/…` | Inscription, connexion, profil (gestion par django-userena) |
| ✉️ Contact | `/contact` | Formulaire envoyé par e-mail aux organisateurs |
| ⚖️ Mentions légales | `/mention` | |
| 🔧 Administration | `/admin/` | Gestion des rencontres, membres, sujets et votes |

## Stack technique

| Couche | Technologies |
|---|---|
| Langage / framework | Python **2.7**, Django **1.9.6** |
| Base de données | MySQL avec **GeoDjango** (`django.contrib.gis`) |
| Comptes | django-userena, django-guardian, easy-thumbnails |
| Frise des rencontres | django-timelinejs |
| Votes | django-voting |
| Cartographie | django-leaflet, geopy (géocodage des adresses) |
| Éditeur de contenu | django-ckeditor |
| Front | Bootstrap 3, jQuery 3, Font Awesome 4 (installés avec Bower) |

> ⚠️ Le projet date de 2016 et utilise des versions anciennes (Python 2, Django 1.9). Elles ne reçoivent plus de correctifs de sécurité. Voir la section [Pistes d'évolution](#-pistes-dévolution).

## Architecture

```text
Dojo-Entreprises-Agiles/
└── dojo_entreprises_agiles_env/
    ├── manage.py
    ├── requirements.txt          # dépendances Python
    ├── bower.json / .bowerrc     # dépendances front (Bootstrap, jQuery, Font Awesome)
    ├── mon_site/                 # configuration du projet
    │   ├── settings.py
    │   ├── urls.py               # routage principal
    │   ├── wsgi.py
    │   ├── forms.py              # formulaire d'inscription étendu
    │   └── templates/            # base.html, header.html, footer.html, userena/
    ├── app_1/                    # pages publiques, contact, inscriptions
    │   ├── models.py             # Inscription
    │   ├── views.py
    │   ├── urls.py
    │   ├── templates/            # homepage, discussions, membre, contact, mention…
    │   └── static/               # CSS, JS, images
    ├── accounts/                 # profil utilisateur (MyProfile) + géocodage
    ├── vote_app/                 # sujets et votes
    └── media/                    # fichiers envoyés (photos de membres) – non versionné
```

### Modèle de données

```mermaid
erDiagram
    USER ||--|| MYPROFILE : "a un profil"
    MYPROFILE ||--o{ INSCRIPTION : "s'inscrit"
    TIMELINEEVENT ||--o{ INSCRIPTION : "accueille"
    TIMELINE ||--o{ TIMELINEEVENT : "contient"
    SUJETCATEGORIE ||--o{ SUJETVOTE : "regroupe"

    MYPROFILE {
        string nom_activite
        string adresse_activite
        text description
        url website
        email contact_mail
        bool vip
        point gps
    }
    INSCRIPTION {
        int user
        int choice_event
    }
    SUJETCATEGORIE {
        string nom
    }
    SUJETVOTE {
        string subject
    }
```

- `MyProfile.vip` : les membres « vip » sont affichés sur la page d'accueil et considérés comme actifs.
- `MyProfile.gps` : calculé automatiquement à partir de l'adresse avant chaque enregistrement.
- Les rencontres sont des `TimelineEvent` rattachés à la `Timeline` d'identifiant **1**.

## Installation

### Prérequis

- **Python 2.7** et `virtualenv`
- **MySQL** (ou MariaDB) avec les extensions spatiales
- Bibliothèques GeoDjango : **GDAL, GEOS, PROJ**
- En-têtes de développement MySQL (pour compiler `MySQL-python`)
- **Node.js**, `npm` et **Bower** pour les bibliothèques front
- Git

Exemple sous Debian / Ubuntu :

```bash
sudo apt install python2.7 python-dev virtualenv git \
    mysql-server libmysqlclient-dev \
    gdal-bin libgdal-dev libgeos-dev libproj-dev \
    nodejs npm
sudo npm install -g bower
```

### Pas à pas

```bash
# 1. Récupérer le code
git clone https://github.com/FormationCreationNumerique/Dojo-Entreprises-Agiles.git
cd Dojo-Entreprises-Agiles/dojo_entreprises_agiles_env

# 2. Environnement virtuel Python 2.7
virtualenv -p python2.7 venv
source venv/bin/activate

# 3. Dépendances Python
pip install -r requirements.txt

# 4. Dépendances front (installées dans app_1/static/bower_components)
bower install

# 5. Base de données MySQL
mysql -u root -p -e "CREATE DATABASE dojoagile CHARACTER SET utf8 COLLATE utf8_general_ci;"
mysql -u root -p -e "CREATE USER 'dojo_dev'@'localhost' IDENTIFIED BY 'un-mot-de-passe-local';
                     GRANT ALL ON dojoagile.* TO 'dojo_dev'@'localhost';"

# 6. Adapter la configuration locale (voir ci-dessous), puis créer les tables
python manage.py migrate

# 7. Créer un administrateur
python manage.py createsuperuser

# 8. Lancer le serveur de développement
python manage.py runserver
```

Le site répond alors sur <http://127.0.0.1:8000/> et l'administration sur <http://127.0.0.1:8000/admin/>.

### Configuration locale

Dans `mon_site/settings.py`, adaptez pour votre poste :

| Réglage | Valeur de développement |
|---|---|
| `DEBUG` | `True` (sinon les fichiers statiques ne sont pas servis) |
| `DATABASES` | nom, utilisateur et mot de passe de **votre** base locale |
| `ALLOWED_HOSTS` | ajouter `localhost` et `127.0.0.1` |
| `STATIC_ROOT` | un dossier local (la valeur actuelle est un chemin du serveur de production) |

> Voir la section [Sécurité](#-sécurité--à-lire-avant-de-publier) pour sortir ces réglages du code.

### Données minimales pour que le site s'affiche

Après la migration, ouvrez `/admin/` et créez :

1. Un **site** d'identifiant 1 (`Sites`), généralement présent par défaut.
2. Une **Timeline** d'identifiant **1** (application *Timelinejs*).
3. Au moins **deux événements** (`Timeline events`) rattachés à cette timeline : la page d'accueil affiche le plus récent comme « prochaine rencontre » et le suivant comme « dernière rencontre ».
4. Quelques **sujets** et **catégories** pour la page des problématiques.

Les profils des membres se créent via `/accounts/mysignup/` ou l'administration. Cochez **vip** pour les faire apparaître sur l'accueil.

## Sécurité : à lire avant de publier

L'analyse du dépôt a relevé des éléments qui ne doivent pas rester dans un dépôt GitHub, surtout s'il est public. **Aucune valeur n'est reproduite ici.**

| Élément | Où | Action recommandée |
|---|---|---|
| `SECRET_KEY` Django | `mon_site/settings.py` | La régénérer, la sortir du code |
| Identifiants MySQL de production | `mon_site/settings.py` | **Changer le mot de passe**, passer par l'environnement |
| Mot de passe MySQL (compte root) | `mon_site/site_settings.py.save` (suivi par Git) | **Changer le mot de passe**, supprimer le fichier |
| Clé d'API Google Maps | `accounts/models.py` | **La révoquer** dans la console Google Cloud, en créer une restreinte par domaine |
| Journaux `access.log` (≈ 7 Mo) et `error.log` | `mon_site/` (suivis par Git) | Les retirer du dépôt : ils contiennent les adresses IP des visiteurs (RGPD) |
| Adresse e-mail de destination du formulaire de contact | `app_1/views.py` | La déplacer dans un réglage |

⚠️ Même après suppression, ces valeurs **restent dans l'historique Git**. Considérez-les comme compromises : changez les mots de passe et révoquez la clé plutôt que de seulement les effacer. Pour purger l'historique, utilisez [`git filter-repo`](https://github.com/newren/git-filter-repo) ou [BFG Repo-Cleaner](https://rtyley.github.io/bfg-repo-cleaner/).

### Étapes de nettoyage

```bash
# Retirer du suivi les fichiers sensibles (sans les supprimer du disque)
git rm --cached dojo_entreprises_agiles_env/mon_site/access.log \
               dojo_entreprises_agiles_env/mon_site/error.log \
               dojo_entreprises_agiles_env/mon_site/site_settings.py.save
```

Ajoutez ensuite au `.gitignore` :

```gitignore
*.log
*.save
.env
venv/
```

### Variables d'environnement (recommandé)

Le code actuel lit ses réglages directement dans `settings.py`. Pour passer en variables d'environnement, remplacez les valeurs en dur par :

```python
import os

SECRET_KEY = os.environ["DJANGO_SECRET_KEY"]
DEBUG = os.environ.get("DJANGO_DEBUG", "False") == "True"

DATABASES = {
    "default": {
        "ENGINE": "django.contrib.gis.db.backends.mysql",
        "NAME": os.environ.get("DB_NAME", "dojoagile"),
        "USER": os.environ["DB_USER"],
        "PASSWORD": os.environ["DB_PASSWORD"],
        "HOST": os.environ.get("DB_HOST", "localhost"),
    }
}

GOOGLE_GEOCODING_API_KEY = os.environ.get("GOOGLE_GEOCODING_API_KEY", "")
CONTACT_EMAIL = os.environ.get("CONTACT_EMAIL", "")
```

| Variable | Rôle |
|---|---|
| `DJANGO_SECRET_KEY` | Clé secrète Django |
| `DJANGO_DEBUG` | `True` en local, `False` en production |
| `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST` | Connexion MySQL |
| `GOOGLE_GEOCODING_API_KEY` | Clé de géocodage des adresses des membres |
| `CONTACT_EMAIL` | Destinataire du formulaire de contact |

Générer une nouvelle clé secrète :

```bash
python -c "from django.utils.crypto import get_random_string; print(get_random_string(50))"
```

## Déploiement

Le site de production tourne sur un serveur dédié (VPS) avec `DEBUG = False`.

1. Mettre à jour le code, les dépendances (`pip install -r requirements.txt`) et le front (`bower install`).
2. Appliquer les migrations : `python manage.py migrate`.
3. Collecter les fichiers statiques vers `STATIC_ROOT` : `python manage.py collectstatic`.
4. Servir l'application via WSGI (`mon_site/wsgi.py`) avec Apache + `mod_wsgi`, ou Gunicorn derrière Nginx.
5. Faire servir `/static/` et `/media/` directement par le serveur web.
6. Activer HTTPS (Let's Encrypt).
7. Sauvegarder régulièrement la base `dojoagile` et le dossier `media/`.

> En production, l'envoi d'e-mails est désactivé (`EmailBackend` factice). Pour que le formulaire de contact et les e-mails d'activation de compte fonctionnent réellement, configurez un backend SMTP (`EMAIL_HOST`, `EMAIL_HOST_USER`, `EMAIL_HOST_PASSWORD`, `EMAIL_USE_TLS`).

## Pistes d'évolution

- Migrer vers **Python 3** et une version de Django encore supportée (LTS).
- Remplacer `MySQL-python` (abandonné) par `mysqlclient`, ou passer à PostgreSQL / PostGIS.
- Ajouter des **tests** (les fichiers `tests.py` sont vides).
- Remplacer `django-userena` et `django-timelinejs`, peu maintenus.
- Nettoyer le dépôt : fichiers `.pyc`, dossiers `__pycache__` et `.sass-cache`, anciennes versions de gabarits (`contact - V1.html`, `discussions V2.html`).
- Mettre en place une intégration continue (GitHub Actions).

## Contribuer

Les contributions sont les bienvenues.

1. Forkez le dépôt
2. Créez une branche : `git checkout -b ma-fonctionnalite`
3. Committez : `git commit -m "Ajout de ma fonctionnalité"`
4. Poussez : `git push origin ma-fonctionnalite`
5. Ouvrez une Pull Request

## Licence

Projet distribué sous licence **MIT** (voir `bower.json`). Ajoutez un fichier `LICENSE` à la racine du dépôt pour la formaliser.

## Contact et communauté

- 🌐 Site : <https://dojoentreprisesagiles.fr/>
- 📘 Facebook : <https://www.facebook.com/DojoEntreprisesAgiles/>
- 🐦 Twitter : <https://twitter.com/DojoEtsAgiles>
- ▶️ YouTube : <https://www.youtube.com/c/Dojo+Entreprises+Agiles>

<div align="center">

*Fait avec ❤️ en Lozère*

</div>
