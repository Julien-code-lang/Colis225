# Colis225 Professionnel – gares routières

Version Django en français, interface simplifiée et identité vert/blanc/orange inspirée du drapeau ivoirien.

## Fonctions incluses
- Accueil public et suivi par référence + téléphone du destinataire.
- Connexion, tableau de bord, recherche et fiche colis.
- Enregistrement, référence unique, code retrait, historique et transitions de statuts.
- Gestion consultative des gares, lignes, chauffeurs, véhicules et voyages via les listes et l’administration Django.
- Reçu/fiche imprimable depuis le navigateur, rapports simples.
- Jeu de données de démonstration et tests automatisés de base.

## Installation Windows PowerShell
Dans VS Code, ouvrir le dossier qui contient manage.py puis exécuter :

```powershell
python --version
python -m venv venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass -Force
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python manage.py migrate --run-syncdb
python manage.py seed_demo
python manage.py test
python manage.py createsuperuser
python manage.py runserver
```
Ouvrir http://127.0.0.1:8000/

## Comptes de démonstration
responsable / colis225 ; guichetier / colis225. Changez ces mots de passe avant toute utilisation réelle.

## o2switch
Le fichier passenger_wsgi.py est fourni. Pour MariaDB, définir DB_NAME, DB_USER, DB_PASSWORD, DB_HOST et DB_PORT. Ajouter `PyMySQL>=1.1` dans requirements.txt puis réinstaller les dépendances dans l'environnement Python o2switch. Configurer DJANGO_SECRET_KEY, DJANGO_DEBUG=False, DJANGO_ALLOWED_HOSTS et CSRF_TRUSTED_ORIGINS, exécuter migrate --run-syncdb et collectstatic --noinput, puis redémarrer Passenger.

## Limites à connaître
Cette archive est un nouveau socle fonctionnel à tester, pas la récupération de l'ancienne base ni de l'ancien code. Les listes gares/lignes/chauffeurs/véhicules/voyages sont consultatives et leur création/modification se fait via /admin/ pour l'instant. Paiements, SMS/WhatsApp réels, GPS, QR code et synchronisation hors-ligne avancée ne sont pas intégrés. Les profils sont créés automatiquement mais les permissions multi-gares et les restrictions fines doivent être renforcées avant un usage commercial. Le code de retrait est visible dans la fiche interne : limiter strictement l'accès à cette page.
