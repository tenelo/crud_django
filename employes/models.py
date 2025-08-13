from django.db import models

# Create your models here.


class Postes(models.Model):
    id = models.AutoField(primary_key=True)
    poste = models.CharField(max_length=100)

    def __str__(self):
        return self.poste

class Employes(models.Model):
    id = models.AutoField(primary_key=True)
    nom = models.CharField(max_length=100)
    email = models.EmailField()
    salaire = models.IntegerField()
    poste = models.ForeignKey(Postes, on_delete=models.CASCADE)

    def __str__(self):
        return self.nom
