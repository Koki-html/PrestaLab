from django.db import models

# Create your models here.
class Categoria(models.Model):
    nombre = models.CharField(max_length=255, unique=True)
    descripcion = models.TextField(blank=True, default='')
    estado = models.BooleanField(default=True)
    def __str__(self):
        return self.nombre
