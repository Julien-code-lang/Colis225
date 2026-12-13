from django.contrib import admin
from .models import Gare,Ligne,Chauffeur,Vehicule,Voyage,Colis,Historique,Profil
admin.site.register([Gare,Ligne,Chauffeur,Vehicule,Voyage,Colis,Historique,Profil])
