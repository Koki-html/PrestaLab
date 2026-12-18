from django.urls import path
from . import views

urlpatterns = [
    path('listar/', views.categoria_listar, name='categoria_listar'),
    path('detalle/<int:pk>/', views.categoria_detalle, name='categoria_detalle'),
    path('registrar/', views.categoria_registrar, name='categoria_registrar'),
    path('actualizar/<int:pk>/', views.categoria_actualizar, name='categoria_actualizar'),
    path('eliminar/<int:pk>/', views.categoria_eliminar, name='categoria_eliminar')
]