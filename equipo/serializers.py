from rest_framework import serializers
from .models import Equipo

class EquipoSerializer(serializers.ModelSerializer):
    disponible = serializers.SerializerMethodField()

    class Meta:
        model = Equipo
        fields = '__all__'
        read_only_fields = ('disponible',)

    def get_disponible(self, equipo):
        if not equipo.estado:
            return False
        return not equipo.prestamos.filter(fecha_devolucion__isnull=True).exists()