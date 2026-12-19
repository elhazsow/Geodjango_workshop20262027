from django.core import serializers
from django.shortcuts import render
from mon_application.models import Commune, Etablissement
from .forms import EtablissementForm,EtablissementModelForm
from django.shortcuts import redirect
from django.core.paginator import Paginator
from django.http import HttpResponse, JsonResponse

# Create your views here.


def etablissement_list(request):
    etablissements = Etablissement.objects.all()
    paginator=Paginator(etablissements,25)  # Affiche 25 établissements par page
    page_number=request.GET.get('page')
    etablissment_paginated=paginator.get_page(page_number)
    return render(request, 'etablissement_list.html', {'etablissements': etablissements, 'page_obj': etablissment_paginated})


def detail_etablissement(request, id):
    etablissement = Etablissement.objects.get(id=id)
    context = {
        'etablissement': etablissement
    }   
    return render(request, 'detail.html', context)


def home(request):
    return render(request, 'home.html')


def creer_etablissement(request):
    if request.method == 'POST':
        form = EtablissementModelForm(request.POST)
        if form.is_valid():
            etablissement = form.save()
            return redirect('etablissement_list')
    else:
        form = EtablissementModelForm()
    
    return render(request, 'creer_etablissement.html', {'form': form})


def map_view(request):
    etablissements = Etablissement.objects.all()
    communes = Commune.objects.all()
    communes_json=serializers.serialize('geojson', communes, geometry_field='geom')
    etablissements_json=serializers.serialize('geojson', etablissements, geometry_field='geom')
    return render(request, 'map.html', {'etablissements_json': etablissements_json, 'communes_json': communes_json})





def geojson_data(request):
    geojson={
    "type": "FeatureCollection",
    "features": []
        }
    etablissements = Etablissement.objects.select_related('categorie').all()
    
    for eta in etablissements:
        geojson['features'].append({
        "type": "Feature",
        "properties": {
            "nom":eta.nom,
            "categorie_nom":eta.categorie.nom,
            
            },
        "geometry": {
            "type": "Point",
            "coordinates": [
            eta.geom.x,
            eta.geom.y
            ]
        }
        })
        
    return JsonResponse(geojson,json_dumps_params={
    "ensure_ascii": False
})
 