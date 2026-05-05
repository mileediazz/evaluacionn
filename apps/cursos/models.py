from django.db import models

# Create your models here.
from apps.materia.models import Materias

class Cursos(models.Model):
    nombre=models.CharField(max_length=100)
    division=models.IntegerField()
    materia=models.OneToOneField(Materias,on_delete=models.CASCADE)
    
    def __str__(self):
        return self.nombre 