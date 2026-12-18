
from django.utils import timezone
from django.db import transaction
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from .models import Prestamo
from .permissions import PrestamoAcceso
from .serializers import PrestamoSerializer
from equipo.models import Equipo

# Create your views here.
@api_view (['GET'])
@permission_classes([PrestamoAcceso])
def prestamo_listar(request):
    if request.user.is_staff:
        prestamos = Prestamo.objects.all()
    else:
        prestamos = Prestamo.objects.filter(id_usuario=request.user)
    serializer = PrestamoSerializer(prestamos, many=True)

    return Response(serializer.data)

@api_view(['GET'])
@permission_classes([PrestamoAcceso])
def prestamo_detalle(request, pk):
    try:
        prestamo = Prestamo.objects.get(pk=pk)
    except Prestamo.DoesNotExist:
        return Response({'error': 'Prestamo no encontrado'}, status=404)

    if not request.user.is_staff and prestamo.id_usuario_id != request.user.id:
        return Response({'error': 'No autorizado para consultar este préstamo'}, status=403)

    serializer = PrestamoSerializer(prestamo)
    return Response(serializer.data)


@api_view(['POST'])
@permission_classes([PrestamoAcceso])
def prestamo_registrar(request):
    data = request.data.copy()

    data.pop('fecha_prestamo', None)
    data.pop('fecha_devolucion', None)

    serializer = PrestamoSerializer(data=data)

    if serializer.is_valid():
        usuario_prestamo = serializer.validated_data['id_usuario']
        if not request.user.is_staff and usuario_prestamo.pk != request.user.pk:
            return Response(
                {'error': 'Solo un administrador puede asignar préstamos a otra persona'},
                status=403,
            )

        with transaction.atomic():
            equipo = Equipo.objects.select_for_update().get(
                pk=serializer.validated_data['id_equipo'].pk
            )

            if not equipo.estado:
                return Response(
                    {'error': 'El equipo está inactivo y no puede prestarse'},
                    status=400
                )

            if Prestamo.objects.filter(
                id_equipo=equipo,
                fecha_devolucion=None
            ).exists():
                return Response(
                    {'error': 'El equipo ya tiene un préstamo vigente'},
                    status=400
                )

            prestamo = serializer.save(id_equipo=equipo)

        return Response(
            PrestamoSerializer(prestamo).data,
            status=201
        )

    return Response(serializer.errors, status=400)


@api_view(['PUT'])
@permission_classes([PrestamoAcceso])
def prestamo_devolver(request, pk):
    try:
        prestamo = Prestamo.objects.get(pk=pk)
    except Prestamo.DoesNotExist:
        return Response({'error': 'Prestamo no encontrado'}, status=404)

    if not request.user.is_staff and prestamo.id_usuario_id != request.user.id:
        return Response({'error': 'No autorizado para devolver este préstamo'}, status=403)

    if prestamo.fecha_devolucion is not None:
        return Response({'error': 'El prestamo ya ha sido devuelto'}, status=400)

    prestamo.fecha_devolucion = timezone.now()
    prestamo.save()

    serializer = PrestamoSerializer(prestamo)
    return Response(
        {'message': 'Prestamo devuelto correctamente', 'prestamo': serializer.data},
        status=200,
    )