from django.db import models

# Create your models here.
from apps.recursos.models import Recursos

class Profesor(models.Model):
    nombre= models.CharField(max_length=100)
    apellido=models.CharField(max_length=100)
    dni=models.IntegerField()
    curso=models.IntegerField()
    Recursos=models.ForeignKey(Recursos,on_delete=models.CASCADE)
    
    def __str__(self):
        return self.nombre