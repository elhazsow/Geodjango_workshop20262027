from django.shortcuts import render

from mon_application.models import Etablissement

# Create your views here.

def etablissement_list(request):
    etablissements = Etablissement.objects.all()
    return render(request, 'etablissement_list.html', {'etablissements': etablissements})
