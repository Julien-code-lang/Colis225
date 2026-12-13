import os,sys
BASE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,BASE)
os.environ.setdefault("DJANGO_SETTINGS_MODULE","colis225.settings")
from django.core.wsgi import get_wsgi_application
application=get_wsgi_application()
