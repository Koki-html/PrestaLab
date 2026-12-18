from django.urls import path
from . import views

urlpatterns = [
    path('listar/', views.equipo_listar, name='equipo_listar'),
    path('detalle/<int:pk>/', views.equipo_detalle, name='equipo_detalle'),
    path('registrar/', views.equipo_registrar, name='equipo_registrar'),
    path('actualizar/<int:pk>/', views.equipo_actualizar, name='equipo_actualizar'),
    path('eliminar/<int:pk>/', views.equipo_eliminar, name='equipo_eliminar'),
]