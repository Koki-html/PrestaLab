from django.utils import timezone
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from .models import Equipo
from .permissions import LecturaOAdmin
from .serializers import EquipoSerializer
from prestamo.models import Prestamo

@api_view(['GET'])
@permission_classes([LecturaOAdmin])
def equipo_listar(request):
    equipos = Equipo.objects.all()
    serializer = EquipoSerializer(equipos, many=True)
    return Response(serializer.data)

@api_view(['GET'])
@permission_classes([LecturaOAdmin])
def equipo_detalle(request, pk):
    try:
        equipo = Equipo.objects.get(pk=pk)
    except Equipo.DoesNotExist:
        return Response({'error': 'Equipo no encontrado'}, status=404)

    serializer = EquipoSerializer(equipo)
    return Response(serializer.data)

@api_view(['POST'])
@permission_classes([LecturaOAdmin])
def equipo_registrar(request):
    if request.user.is_staff:
        serializer = EquipoSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)
    else:
        return Response({'error': 'Método no permitido - Usuario no autorizado'}, status=405)
    
@api_view(['PUT'])
@permission_classes([LecturaOAdmin])
def equipo_actualizar(request, pk):
    if request.user.is_staff:
        try:
            equipo = Equipo.objects.get(pk=pk)
        except Equipo.DoesNotExist:
            return Response({'error': 'Equipo no encontrado'}, status=404)

        serializer = EquipoSerializer(equipo, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)
    else:
        return Response({'error': 'Método no permitido - Usuario no autorizado'}, status=405)
    
@api_view(['DELETE'])
@permission_classes([LecturaOAdmin])
def equipo_eliminar(request, pk):
    if request.user.is_staff:
        try:
            equipo = Equipo.objects.get(pk=pk)
        except Equipo.DoesNotExist:
            return Response({'error': 'Equipo no encontrado'}, status=404)
        
        if Prestamo.objects.filter(id_equipo=equipo).exists():
            equipo.estado = False
            equipo.save(update_fields=['estado'])
            return Response({'message': 'El equipo tiene préstamos activos y ha sido inhabilitado'}, status=200)
        
        else:
            equipo.delete()
            return Response({'message': 'Equipo eliminado exitosamente'}, status=200)
    else:
        return Response({'error': 'Método no permitido - Usuario no autorizado'}, status=405)