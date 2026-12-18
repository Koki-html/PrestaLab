from .models import Prestamo
from django.utils import timezone

def registrar_prestamo(id_equipo, id_usuario, observacion=''):
    prestamo = Prestamo(
        id_equipo_id=id_equipo,
        id_usuario_id=id_usuario,
    )
    prestamo.save()
    return prestamo

def listar_prestamos():
    return Prestamo.objects.all()

def buscar_prestamo_por_id(prestamo_id):
    return Prestamo.objects.get(id=prestamo_id)

def registrar_devolucion(prestamo_id):
    prestamo = Prestamo.objects.get(id=prestamo_id)
    prestamo.fecha_devolucion = timezone.now()
    prestamo.save()
    return prestamo

def Comprobar_prestamo_activo(id_equipo):
    prestamos = Prestamo.objects.filter(id_equipo=id_equipo, fecha_devolución__isnull=True)
    return prestamos.exists()