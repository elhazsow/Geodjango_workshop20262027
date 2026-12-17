from django.contrib import admin
from django.contrib.gis.admin import  GISModelAdmin
from leaflet.admin import LeafletGeoAdmin

from mon_application.models import Categorie, Etablissement, Commune

# Register your models here.

admin.site.register(Commune, GISModelAdmin)
admin.site.register(Categorie)
admin.site.register(Etablissement, GISModelAdmin)
