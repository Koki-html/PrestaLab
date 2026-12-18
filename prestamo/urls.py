from django.urls import path
from . import views

urlpatterns = [
    path('', views.prestamo_listar, name='prestamo_listar'),
    path('<int:pk>/', views.prestamo_detalle, name='prestamo_detalle'),
    path('registrar/', views.prestamo_registrar, name='prestamo_registrar'),
    path('devolver/<int:pk>/', views.prestamo_devolver, name='prestamo_devolver'),
]