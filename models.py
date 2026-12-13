import secrets
from django.conf import settings
from django.db import models
from django.utils import timezone
class Gare(models.Model):
 code=models.CharField(max_length=8,unique=True); nom=models.CharField(max_length=100); ville=models.CharField(max_length=80); telephone=models.CharField(max_length=25,blank=True); active=models.BooleanField(default=True)
 def __str__(self): return f"{self.nom} – {self.ville}"
 class Meta: ordering=["ville","nom"]
class Ligne(models.Model):
 origine=models.ForeignKey(Gare,on_delete=models.PROTECT,related_name="departures"); destination=models.ForeignKey(Gare,on_delete=models.PROTECT,related_name="arrivals"); duree_minutes=models.PositiveIntegerField(default=0); tarif_fcfa=models.PositiveIntegerField(default=0); active=models.BooleanField(default=True)
 def __str__(self): return f"{self.origine.ville} → {self.destination.ville}"
class Chauffeur(models.Model):
 nom=models.CharField(max_length=120); telephone=models.CharField(max_length=25); permis=models.CharField(max_length=60,blank=True); actif=models.BooleanField(default=True)
 def __str__(self): return self.nom
class Vehicule(models.Model):
 TYPES=[("Gbaka","Gbaka"),("Massa","Massa"),("Minicar","Minicar"),("Car","Car")]
 immatriculation=models.CharField(max_length=30,unique=True); type=models.CharField(max_length=20,choices=TYPES,default="Massa"); capacite=models.PositiveIntegerField(default=15); actif=models.BooleanField(default=True)
 def __str__(self): return f"{self.immatriculation} ({self.type})"
class Voyage(models.Model):
 ETATS=[("PREVU","Prévu"),("PARTI","Parti"),("ARRIVE","Arrivé"),("ANNULE","Annulé")]
 ligne=models.ForeignKey(Ligne,on_delete=models.PROTECT); chauffeur=models.ForeignKey(Chauffeur,on_delete=models.PROTECT); vehicule=models.ForeignKey(Vehicule,on_delete=models.PROTECT); depart=models.DateTimeField(); statut=models.CharField(max_length=10,choices=ETATS,default="PREVU")
 def __str__(self): return f"{self.ligne} – {self.depart:%d/%m/%Y %H:%M}"
class Colis(models.Model):
 ETATS=[("ENREGISTRE","Enregistré"),("EN_TRANSIT","En transit"),("ARRIVE","Arrivé"),("RETIRE","Retiré"),("LITIGE","En litige"),("ANNULE","Annulé")]
 CATEGORIES=[("Document","Document"),("Petit colis","Petit colis"),("Colis moyen","Colis moyen"),("Gros colis","Gros colis"),("Fragile","Fragile")]
 reference=models.CharField(max_length=32,unique=True,blank=True); expediteur=models.CharField(max_length=120); tel_expediteur=models.CharField(max_length=25); destinataire=models.CharField(max_length=120); tel_destinataire=models.CharField(max_length=25); ligne=models.ForeignKey(Ligne,on_delete=models.PROTECT); voyage=models.ForeignKey(Voyage,on_delete=models.SET_NULL,null=True,blank=True); categorie=models.CharField(max_length=30,choices=CATEGORIES,default="Petit colis"); description=models.CharField(max_length=240,blank=True); quantite=models.PositiveIntegerField(default=1); poids=models.DecimalField(max_digits=7,decimal_places=2,null=True,blank=True); fragile=models.BooleanField(default=False); frais=models.PositiveIntegerField(default=0); statut=models.CharField(max_length=12,choices=ETATS,default="ENREGISTRE"); code_retrait=models.CharField(max_length=6,blank=True); gare_depot=models.ForeignKey(Gare,on_delete=models.PROTECT,related_name="deposes"); gare_arrivee=models.ForeignKey(Gare,on_delete=models.PROTECT,related_name="recus"); cree_par=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.PROTECT); cree_le=models.DateTimeField(default=timezone.now); modifie_le=models.DateTimeField(auto_now=True); retire_le=models.DateTimeField(null=True,blank=True)
 def save(self,*a,**kw):
  if not self.reference: self.reference=f"C225-{timezone.now():%y%m%d}-{secrets.token_hex(3).upper()}"
  if not self.code_retrait: self.code_retrait=f"{secrets.randbelow(900000)+100000}"
  super().save(*a,**kw)
 def __str__(self): return self.reference
 class Meta: ordering=["-cree_le"]
class Historique(models.Model):
 colis=models.ForeignKey(Colis,on_delete=models.CASCADE,related_name="historique"); ancien=models.CharField(max_length=12,blank=True); nouveau=models.CharField(max_length=12,choices=Colis.ETATS); note=models.CharField(max_length=250,blank=True); agent=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.PROTECT); date=models.DateTimeField(default=timezone.now)
 class Meta: ordering=["-date"]
class Profil(models.Model):
 ROLES=[("ADMIN","Administrateur"),("RESPONSABLE","Responsable"),("GUICHETIER","Guichetier"),("CHAUFFEUR","Chauffeur")]
 user=models.OneToOneField(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name="profil"); role=models.CharField(max_length=20,choices=ROLES,default="GUICHETIER"); gare=models.ForeignKey(Gare,on_delete=models.SET_NULL,null=True,blank=True)
