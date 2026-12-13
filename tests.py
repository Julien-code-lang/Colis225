from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse
from .models import Gare,Ligne,Colis
class ParcoursColisTests(TestCase):
 def setUp(self):
  self.u=User.objects.create_user("agent",password="Testpass123!")
  self.a=Gare.objects.create(code="ADJ",nom="Adjamé",ville="Abidjan"); self.b=Gare.objects.create(code="ADZ",nom="Adzopé",ville="Adzopé")
  self.l=Ligne.objects.create(origine=self.a,destination=self.b); self.client.login(username="agent",password="Testpass123!")
 def test_dashboard_requires_auth(self):
  self.client.logout(); self.assertEqual(self.client.get(reverse("dashboard")).status_code,302)
 def test_public_tracking_never_shows_pickup_code(self):
  o=Colis.objects.create(expediteur="A",tel_expediteur="1",destinataire="B",tel_destinataire="2",ligne=self.l,gare_depot=self.a,gare_arrivee=self.b,cree_par=self.u)
  res=self.client.post(reverse("suivi"),{"reference":o.reference,"telephone":"2"}); self.assertContains(res,o.reference); self.assertNotContains(res,o.code_retrait)
