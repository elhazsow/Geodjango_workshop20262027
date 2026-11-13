from django.contrib import admin
from django.urls import path

from mon_application import views

urlpatterns = [
    path('etablissements/', views.etablissement_list, name='etablissement_list'),
    # path('detail_etablissement/', views.detail_etablissement, nom="detail"),
]