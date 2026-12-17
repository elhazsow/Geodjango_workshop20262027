from pathlib import Path
from django.contrib.gis.utils import LayerMapping
from mon_application.models import Commune


commune_mapping = {
    "nom": "NOM_COMM",
    "poly": "POLYGON",
}






commune_shp = Path(__file__).resolve().parent.joinpath("data","Com_Dept_Thies","Limites_communes_thies.shp")

#  https://docs.djangoproject.com/fr/6.0/ref/contrib/gis/layermapping/
 
def run(verbose=True):
    print('chargement communes ... ')
    lm_commune = LayerMapping(Commune, commune_shp, commune_mapping, transform=True)
    lm_commune.save(strict=False, verbose=verbose)
    print('chargement communes effectif \n**********************************************\n  ')
   