from django import forms
from django.contrib.gis import forms as gis_forms
from .models import Etablissement, Categorie
from leaflet.forms.widgets import LeafletWidget


class EtablissementForm(forms.Form):
    
    """ 
    exemple de widget : forms.CheckboxSelectMultiple, forms.Select, forms.RadioSelect, forms.Textarea, forms.TextInput, forms.NumberInput,
    forms.EmailInput, forms.URLInput, forms.PasswordInput, forms.FileInput, forms.ClearableFileInput, forms.DateInput, forms.DateTimeInput,
    forms.TimeInput, forms.SelectDateWidget, forms.SplitDateTimeWidget, forms.SplitHiddenDateTimeWidget
    """
    
    nom = forms.CharField(max_length=100, label='Nom de l\'établissement', widget=forms.TextInput(attrs={'class': 'form-control'}))
    categorie = forms.ModelChoiceField(queryset=Categorie.objects.all(), label='Catégorie', widget=forms.Select(attrs={'class': 'form-control'}),empty_label="Sélectionnez une catégorie")
    geom = gis_forms.PointField(label='Coordonnées géographiques', widget=gis_forms.OSMWidget(attrs={'map_width': 800, 'map_height': 500}), required=False)


class EtablissementModelForm(forms.ModelForm):
    categorie = forms.ModelChoiceField(queryset=Categorie.objects.all(), label='Catégorie', widget=forms.Select(attrs={'class': 'form-control'}))
    
    class Meta:
        model = Etablissement
        fields = ['nom', 'categorie']
        widgets = {
            'nom': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nom de l\'établissement'}),
            'geom': LeafletWidget(attrs={ 'class': 'form-control'}),

        }