from django.contrib import messages
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.db.models import Q,Count
from django.shortcuts import render,redirect,get_object_or_404
from django.utils import timezone
from .models import Colis,Gare,Ligne,Chauffeur,Vehicule,Voyage,Historique
from .forms import ColisForm

def gestion_autorisee(r):
 profil=getattr(r.user,"profil",None)
 if not (r.user.is_superuser or (profil and profil.role in ["ADMIN","RESPONSABLE"])): raise PermissionDenied("Accès réservé au responsable ou à l’administrateur.")
def accueil(r): return render(r,"colis/accueil.html")
def connexion(r):
 if r.method=="POST":
  u=authenticate(r,username=r.POST.get("username"),password=r.POST.get("password"))
  if u: login(r,u); return redirect("dashboard")
  messages.error(r,"Identifiants incorrects.")
 return render(r,"colis/connexion.html")
def deconnexion(r): logout(r); return redirect("accueil")
@login_required
def dashboard(r):
 q=Colis.objects.all(); return render(r,"colis/dashboard.html",{"vals":[("Total colis",q.count()),("Dépôts aujourd’hui",q.filter(cree_le__date=timezone.localdate()).count()),("En transit",q.filter(statut="EN_TRANSIT").count()),("Arrivés",q.filter(statut="ARRIVE").count()),("Retirés",q.filter(statut="RETIRE").count())],"litiges":q.filter(statut="LITIGE").count(),"derniers":q.select_related("ligne","gare_arrivee")[:10]})
@login_required
def colis_liste(r):
 q=r.GET.get("q",""); items=Colis.objects.select_related("ligne","gare_arrivee")
 if q: items=items.filter(Q(reference__icontains=q)|Q(expediteur__icontains=q)|Q(destinataire__icontains=q)|Q(tel_destinataire__icontains=q))
 return render(r,"colis/colis_liste.html",{"items":items[:250],"q":q})
@login_required
def colis_nouveau(r):
 f=ColisForm(r.POST or None)
 if f.is_valid():
  o=f.save(commit=False); o.cree_par=r.user; o.save(); Historique.objects.create(colis=o,nouveau=o.statut,note="Dépôt enregistré",agent=r.user); messages.success(r,f"Colis {o.reference} enregistré."); return redirect("colis_detail",pk=o.pk)
 return render(r,"colis/form.html",{"form":f,"titre":"Enregistrer un colis"})
@login_required
def colis_detail(r,pk): return render(r,"colis/detail.html",{"o":get_object_or_404(Colis,pk=pk)})
@login_required
def colis_statut(r,pk):
 o=get_object_or_404(Colis,pk=pk)
 if r.method=="POST":
  n=r.POST.get("statut"); allowed={"ENREGISTRE":["EN_TRANSIT","ANNULE","LITIGE"],"EN_TRANSIT":["ARRIVE","LITIGE"],"ARRIVE":["RETIRE","LITIGE"],"LITIGE":["EN_TRANSIT","ARRIVE","ANNULE"],"RETIRE":[],"ANNULE":[]}
  if n not in allowed.get(o.statut,[]): messages.error(r,"Transition non autorisée.")
  elif n=="RETIRE" and r.POST.get("code_retrait")!=o.code_retrait: messages.error(r,"Code de retrait incorrect.")
  else:
   old=o.statut; o.statut=n
   if n=="RETIRE": o.retire_le=timezone.now()
   o.save(); Historique.objects.create(colis=o,ancien=old,nouveau=n,note=r.POST.get("note","")[:250],agent=r.user); messages.success(r,"Statut mis à jour.")
 return redirect("colis_detail",pk=pk)
def suivi(r):
 o=None; erreur=""
 if r.method=="POST":
  o=Colis.objects.filter(reference__iexact=r.POST.get("reference",""),tel_destinataire=r.POST.get("telephone","")).first()
  if not o: erreur="Aucun colis ne correspond à cette référence et à ce téléphone."
 return render(r,"colis/suivi.html",{"o":o,"erreur":erreur})
@login_required
def gares(r):
 gestion_autorisee(r)
 return render(r,"colis/list.html",{"titre":"Gares","items":Gare.objects.all(),"heads":["Code","Gare","Ville","Téléphone"],"kind":"gares"})
@login_required
def lignes(r):
 gestion_autorisee(r)
 return render(r,"colis/list.html",{"titre":"Lignes","items":Ligne.objects.select_related("origine","destination"),"heads":["Origine","Destination","Durée","Tarif"],"kind":"lignes"})
@login_required
def chauffeurs(r):
 gestion_autorisee(r)
 return render(r,"colis/list.html",{"titre":"Chauffeurs","items":Chauffeur.objects.all(),"heads":["Nom","Téléphone","Permis"],"kind":"chauffeurs"})
@login_required
def vehicules(r):
 gestion_autorisee(r)
 return render(r,"colis/list.html",{"titre":"Véhicules","items":Vehicule.objects.all(),"heads":["Immatriculation","Type","Capacité"],"kind":"vehicules"})
@login_required
def voyages(r):
 gestion_autorisee(r)
 return render(r,"colis/list.html",{"titre":"Voyages","items":Voyage.objects.select_related("ligne","chauffeur","vehicule"),"heads":["Ligne","Chauffeur","Véhicule","Départ","Statut"],"kind":"voyages"})
@login_required
def rapports(r):
 gestion_autorisee(r)
 return render(r,"colis/rapports.html",{"stats":Colis.objects.values("statut").annotate(n=Count("id")),"total":Colis.objects.count()})
