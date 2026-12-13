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

À l'image des BarCamp et des Agile Tour, le Dojo Entreprises Agiles organise des rencontres autour de thématiques et d'ateliers pour progresser ensemble sur les pratiques business. Comme dans un dojo sportif, on se retrouve dans des lieux ouverts au public pour échanger et mesurer l'évolution de nos environnements professionnels.

- 📍 Situé en Lozère : rencontres à Mende et alentours
- 🆓 Gratuit
- 🤝 Basé sur le bon sens et l'échange d'expériences

Le site présente les rencontres, l'annuaire des membres, les solutions d'entrepreneur issues des ateliers, et permet de créer un compte, de s'inscrire à une rencontre et de voter pour les sujets à traiter.

## Fonctionnalités

| Page | Adresse | Description |
|---|---|---|
| 🏠 Accueil | `/` | Prochaine et dernière rencontre, membres mis en avant |
| 💡 Solutions d'entrepreneur | `/solutions-entrepreneur` | Historique des rencontres, comptes rendus, classés par tags |
| 🗳️ Problématiques d'entrepreneur | `/problematiques-entrepreneur/` | Sujets proposés par catégorie, avec vote pour / contre |
| 👥 Membres | `/membre` | Annuaire des entrepreneurs (activité, site web, photo) avec géolocalisation |
| ✍️ Inscription à une rencontre | `/event/{id}/inscription` | Réservé aux utilisateurs connectés |
| 👤 Mon compte | `/accounts/` | Inscription, connexion, profil (gestion par django-userena) |
| ✉️ Contact | `/contact` | Formulaire envoyé par e-mail aux organisateurs |
| ⚖️ Mentions légales | `/mention` | Informations légales du site |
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

- MyProfile : profil d'un membre (activité, adresse, site web). Les membres `vip` apparaissent sur la page d'accueil. La position GPS est calculée à partir de l'adresse.
- Timeline / TimelineEvent : les rencontres, affichées sur l'accueil et sur la page des solutions d'entrepreneur.
- Inscription : lie un membre à une rencontre.
- SujetCategorie / SujetVote : les sujets proposés, classés par catégorie, soumis au vote.

## Contact et communauté

- 🌐 Site : <https://dojoentreprisesagiles.fr/>
- 📘 Facebook : <https://www.facebook.com/DojoEntreprisesAgiles/>
- 🐦 Twitter : <https://twitter.com/DojoEtsAgiles>
- ▶️ YouTube : <https://www.youtube.com/c/Dojo+Entreprises+Agiles>
