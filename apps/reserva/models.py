from django.db import models

# Create your models here.
from apps.materia.models import Materias
from apps.recursos.models import Recursos
from apps.profesor.models import Profesor


class Reserva(models.Model):
    profesor=models.ForeignKey(Profesor,on_delete=models.CASCADE)
    materia=models.ForeignKey(Materias,on_delete=models.CASCADE)
    recursos=models.ForeignKey(Recursos,on_delete=models.CASCADE)
    
    def __str__(self):
        return f"Reserva de {self.profesor}"
    