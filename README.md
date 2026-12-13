# Dojo Entreprises Agiles

Code source du site [dojoentreprisesagiles.fr](https://dojoentreprisesagiles.fr/), développé avec Python 2.7, Django 1.9 et MySQL (GeoDjango).

## À propos

À l'image des BarCamp et des Agile Tour, le **Dojo Entreprises Agiles** organise des rencontres autour de thématiques et d'ateliers pour progresser ensemble sur les pratiques business. Comme dans un dojo sportif, on se retrouve dans des lieux ouverts au public pour échanger et mesurer l'évolution de nos environnements professionnels.

- 📍 **Situé en Lozère** : rencontres à Mende et alentours
- 🆓 **Gratuit**
- 🤝 **Basé sur le bon sens et l'échange d'expériences**

Le site présente les rencontres, l'annuaire des membres, les solutions d'entrepreneur issues des ateliers, et permet de créer un compte, de s'inscrire à une rencontre et de voter pour les sujets à traiter.

## Modèle de données

```mermaid
erDiagram
    USER ||--|| MYPROFILE : "a un profil"
    MYPROFILE ||--o{ INSCRIPTION : "s'inscrit"
    TIMELINE ||--o{ TIMELINEEVENT : "contient"
    TIMELINEEVENT ||--o{ INSCRIPTION : "accueille"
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
    SUJETCATEGORIE {
        string nom
    }
    SUJETVOTE {
        string subject
    }
```

- **MyProfile** : profil d'un membre (activité, adresse, site web). Les membres `vip` apparaissent sur la page d'accueil. La position GPS est calculée à partir de l'adresse.
- **Timeline / TimelineEvent** : les rencontres, affichées sur l'accueil et sur la page des solutions d'entrepreneur.
- **Inscription** : lie un membre à une rencontre.
- **SujetCategorie / SujetVote** : les sujets proposés, classés par catégorie, soumis au vote.

## Démarrage rapide

```bash
git clone https://github.com/FormationCreationNumerique/Dojo-Entreprises-Agiles.git
cd Dojo-Entreprises-Agiles/dojo_entreprises_agiles_env

virtualenv -p python2.7 venv
source venv/bin/activate
pip install -r requirements.txt
bower install

python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Prérequis : Python 2.7, MySQL, GDAL/GEOS/PROJ (GeoDjango), Node.js et Bower. Adaptez ensuite `mon_site/settings.py` à votre base locale et mettez `DEBUG = True` pour le développement.

## Contact et communauté

- 🌐 Site : <https://dojoentreprisesagiles.fr/>
- 📘 Facebook : <https://www.facebook.com/DojoEntreprisesAgiles/>
- 🐦 Twitter : <https://twitter.com/DojoEtsAgiles>
- ▶️ YouTube : <https://www.youtube.com/c/Dojo+Entreprises+Agiles>
