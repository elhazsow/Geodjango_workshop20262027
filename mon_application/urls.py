from django.contrib import admin
from django.urls import path

from mon_application import views

urlpatterns = [
    path('', views.home, name='home'),
    path('etablissements/', views.etablissement_list, name='etablissement_list'),
    path('etablissement/<int:id>/', views.detail_etablissement, name='detail_etablissement'),
    path('creer_etablissement/', views.creer_etablissement, name='creer_etablissement'),
    path('map/', views.map_view, name='map_view'),
    path('api/data.geojson/',views.geojson_data, name='api_etablissement')
]