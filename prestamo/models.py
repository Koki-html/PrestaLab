from django.db import models
from django.contrib.auth.models import User
from equipo.models import Equipo

# Create your models here.
class Prestamo(models.Model):
    id_equipo = models.ForeignKey(Equipo, on_delete=models.PROTECT, related_name='prestamos')
    id_usuario = models.ForeignKey(User, on_delete=models.PROTECT, related_name='prestamos')
    fecha_prestamo = models.DateTimeField(auto_now_add=True)
    fecha_devolucion = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"Prestamo {self.id} - Equipo {self.id_equipo_id} - Usuario {self.id_usuario_id}"