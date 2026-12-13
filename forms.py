from django import forms
from .models import Colis
class ColisForm(forms.ModelForm):
 class Meta:
  model=Colis
  fields=["expediteur","tel_expediteur","destinataire","tel_destinataire","ligne","voyage","categorie","description","quantite","poids","fragile","frais","gare_depot","gare_arrivee"]
  widgets={"description":forms.Textarea(attrs={"rows":2})}
 def __init__(self,*a,**kw):
  super().__init__(*a,**kw)
  for f in self.fields.values(): f.widget.attrs["class"]="form-control"
