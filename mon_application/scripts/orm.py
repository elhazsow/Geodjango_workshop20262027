from mon_application.models import Etablissement
from mon_application.models import  Commune
from django.contrib.gis.gdal import DataSource
from django.contrib.gis.geos import Point
from django.db.models import Q



def run(verbose=True):
    #requête pour récupérer toutes les communes 
    communes = Commune.objects.all()
    print('***********************************************\n')
    print(f"Liste des communes :")
    for commune in communes:
        print(f" - {commune.nom}")
        
        
    #requête pour récupérer tous les établissements d'une commune spécifique 
    etablissements_commune = Etablissement.objects.filter(commune__nom="THIENABA")
    print('************************************************\n')
    
    if etablissements_commune.exists():
        print(f"Établissements dans la commune THIENABA :")
        for etablissement in etablissements_commune:
            print(f" - {etablissement.nom} ({etablissement.categorie.nom})")
            
    print('***********************************************')
    # récuperer une commune spécifique par son nom et afficher ses coordonnées géographiques
    commune_specific = Commune.objects.filter(nom="THIENABA").first()
    if commune_specific:
        print(f"Coordonnées géographiques de la commune {commune_specific.nom} :")
        print(f" - Polygone : {commune_specific.poly}")
        
        
    # requête pour récupérer tous les établissements dans un rayon de 5 km autour d'un point spécifique (exemple : coordonnées de Thies)
    point_thies = Point(-16.9617082, 14.790804, srid=4326)  # Coordonnées UFR SI
    rayon = 5000  # Rayon en mètres
    etablissements_proches = Etablissement.objects.filter(geom__distance_lte=(point_thies, rayon))#((Q(geom__distance_lte=(point_thies, rayon))) & Q(categorie__nom="Hôpital public"))
    print('***********************************************')
    if etablissements_proches.exists():
        print(f"Établissements proches de Thies :")
        for etablissement in etablissements_proches:
            print(f" - {etablissement.nom}")