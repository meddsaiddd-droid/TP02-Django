# TP 02 — Application Django « etudiants »

**Réalisé par :** Mohamed Said

## Installation

```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py loaddata etudiants
python manage.py createsuperuser
python manage.py runserver
```

`loaddata` ajoute les quatre étudiants d'exemple.

## Pages

- `/etudiants/` : liste des étudiants
- `/etudiants/bonjour/?nom=Amina` : message personnalisé
- `/admin/` : administration

## Documents remis

- [REPONSES.txt](REPONSES.txt)
- [SCHEMA_REQUETE.txt](SCHEMA_REQUETE.txt)
- [Capture de la liste](captures/capture_etudiants.png)
- [Capture de l'administration](captures/capture_admin.png)
