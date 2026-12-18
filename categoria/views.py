from django.utils import timezone
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from .models import Categoria
from .permissions import LecturaOAdmin
from .serializer import CategoriaSerializer


@api_view(['GET'])
@permission_classes([LecturaOAdmin])
def categoria_listar(request):
    categorias = Categoria.objects.all()
    serializer = CategoriaSerializer(categorias, many=True)
    return Response(serializer.data)

@api_view(['GET'])
@permission_classes([LecturaOAdmin])
def categoria_detalle(request, pk):
    try:
        categoria = Categoria.objects.get(pk=pk)
    except Categoria.DoesNotExist:
        return Response({'error': 'Categoria no encontrada'}, status=404)

    serializer = CategoriaSerializer(categoria)
    return Response(serializer.data)

@api_view(['POST'])
@permission_classes([LecturaOAdmin])
def categoria_registrar(request):
    if request.user.is_staff:
        serializer = CategoriaSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)
    else:
        return Response({'error': 'Método no permitido - Usuario no autorizado'}, status=405)

@api_view(['PUT'])
@permission_classes([LecturaOAdmin])
def categoria_actualizar(request, pk):
    if request.user.is_staff:
        try:
            categoria = Categoria.objects.get(pk=pk)
        except Categoria.DoesNotExist:
            return Response({'error': 'Categoria no encontrada'}, status=404)

        serializer = CategoriaSerializer(categoria, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)
    else:
        return Response({'error': 'Método no permitido - Usuario no autorizado'}, status=405)
    
@api_view(['DELETE'])
@permission_classes([LecturaOAdmin])
def categoria_eliminar(request, pk):
    if request.user.is_staff:
        try:
            categoria = Categoria.objects.get(pk=pk)
        except Categoria.DoesNotExist:
            return Response({'error': 'Categoria no encontrada'}, status=404)
        if categoria.equipos.exists():
            categoria.estado = False
            categoria.save()
            return Response({'message': 'Categoria inhabilitada exitosamente'}, status=200)
        else:
            categoria.delete()
            return Response({'message': 'Categoria eliminada exitosamente'}, status=200)