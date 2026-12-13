from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth import get_user_model
from .models import Profil
@receiver(post_save,sender=get_user_model())
def create_profile(sender,instance,created,**kwargs):
 if created: Profil.objects.get_or_create(user=instance,defaults={"role":"ADMIN" if instance.is_superuser else "GUICHETIER"})
