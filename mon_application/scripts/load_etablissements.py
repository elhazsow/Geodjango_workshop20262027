from mon_application.models import Etablissement,Categorie
from django.contrib.gis.gdal import DataSource
from django.contrib.gis.utils import LayerMapping
from pathlib import Path


layer_mapping = {
    "nom": "DESIGNATIO",
    "categorie": {"nom": "DESCRIPTIF"},
    "geom": "POINT",
    "commune": {"nom": "CCRCA"},
    }
sante_shp = Path(__file__).parent / 'data' / 'sante_thies' / 'sante_thies.shp'
def run():
    
    # Créer les catégories d'établissements si elles n'existent pas déjà
    categories = ['Hôpital privé','Hôpital public', 'Centre de santé','Centre médico social', 'Poste de santé']
    for category in categories:
        Categorie.objects.get_or_create(nom=category)
    # Charger les doonées des établissements avec leurs catégorie et les coordonnées géographiques
    print('Chargement des établissements de santé ... ')
    LayerMapping(Etablissement, sante_shp, layer_mapping, transform=True).save(strict=False,)
    
    
   
