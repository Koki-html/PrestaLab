from django.db import models
from categoria.models import Categoria

# Create your models here.

class Equipo(models.Model):
    codigo = models.CharField(max_length=255, unique=True)
    nombre = models.CharField(max_length=255)
    id_categoria = models.ForeignKey(Categoria, on_delete=models.PROTECT, related_name='equipos')
    descripcion = models.TextField(blank=True, default='')
    estado = models.BooleanField(default=True)
    
    def __str__(self):
        return self.nombre