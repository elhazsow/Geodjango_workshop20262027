from django.contrib.gis.gdal import DataSource
from django.contrib.gis.geos import GEOSGeometry, Point, MultiPolygon


def run(verbose=True):
    print('***********************************************')
    # Charger les données des communes
    commune_ds = DataSource('mon_application/scripts/data/Com_Dept_Thies/Limites_communes_thies.shp')
    commune_layer = commune_ds[0]
    print(f'couche communes: {commune_layer.fields}\n {commune_layer.srs}\n{commune_layer.geom_type}\n{commune_layer.num_feat}')
    print('***********************************************')
    # # Charger les données des établissements de santé
    sante_ds = DataSource('mon_application/scripts/data/sante_thies/sante_thies.shp')
    sante_layer = sante_ds[0]
    print(f'couche établissements de santé: {sante_layer.fields}\n {sante_layer.srs}\n{sante_layer.geom_type}\n {sante_layer.num_feat}')