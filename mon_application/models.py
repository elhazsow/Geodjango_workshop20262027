from django.db import models

# Create your models here.


class Categorie(models.Model):
    nom = models.CharField(max_length=100, unique=True)
    
    class Meta:
        ordering=['nom']
        
    def __str__(self):
        return self.nom
    
class Etablissement(models.Model):
    nom = models.CharField(max_length=100)
    categorie = models.ForeignKey(Categorie, on_delete=models.PROTECT, related_name='etablissements')
    
    def __str__(self):
            return f'{self.nom}-{self.categorie}'
