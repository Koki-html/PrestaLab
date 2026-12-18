from .models import Equipo

def listar_equipos():
    return Equipo.objects.all()

def Buscar_equipo_por_id(equipo_id):
    return Equipo.objects.get(id=equipo_id)

def crear_equipo(codigo, nombre, id_categoria, descripcion, estado):
    equipo = Equipo(codigo=codigo, nombre=nombre, id_categoria=id_categoria, descripcion=descripcion, estado=estado)
    equipo.save()
    return equipo

def actualizar_equipo(equipo_id, codigo=None, nombre=None, id_categoria=None, descripcion=None, estado=None):
    equipo = Equipo.objects.get(id=equipo_id)
    if codigo is not None:
        equipo.codigo = codigo
    if nombre is not None:
        equipo.nombre = nombre
    if id_categoria is not None:
        equipo.id_categoria = id_categoria
    if descripcion is not None:
        equipo.descripcion = descripcion
    if estado is not None:
        equipo.estado = estado
    equipo.save()
    return equipo   

def eliminar_equipo(equipo_id):
    equipo = Equipo.objects.get(id=equipo_id)
    
def equipo_disponible(equipo_id):
    equipo = Equipo.objects.get(id=equipo_id)
    return equipo.estado == 'disponible'

def Comprobar_categoria_existente(id_categoria):
    return Equipo.objects.filter(id_categoria=id_categoria).exists()