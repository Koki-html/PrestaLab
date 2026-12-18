from .models import Categoria
from equipo.services import Buscar_equipo_por_id

def listar_categorias():
    return Categoria.objects.all()

def buscar_categoria_por_id(categoria_id):
    return Categoria.objects.get(id=categoria_id)

def crear_categoria(nombre, descripcion):
    categoria = Categoria(nombre=nombre, descripcion=descripcion)
    categoria.save()
    return categoria

def actualizar_categoria(categoria_id, nombre=None, descripcion=None):
    categoria = Categoria.objects.get(id=categoria_id)
    if nombre is not None:
        categoria.nombre = nombre
    if descripcion is not None:
        categoria.descripcion = descripcion
    categoria.save()
    return categoria

def eliminar_categoria(categoria_id):

    categoria = Categoria.objects.get(id=categoria_id)
    categoria.delete()
    
def inhabilitar_categoria(categoria_id):
    categoria = Categoria.objects.get(id=categoria_id)
    categoria.estado = 'inhabilitada'
    categoria.save()
    return categoria