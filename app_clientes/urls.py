# app_clientes/urls.py
from django.urls import path
from . import views

app_name = 'app_clientes'

urlpatterns = [
    # URLs para Clientes
    path('', views.listar_clientes, name='listar_clientes'), # Página de inicio mostrará clientes
    path('clientes/', views.listar_clientes, name='listar_clientes'),

    # Estas rutas específicas deben ir ANTES de la ruta dinámica 'cliente/<str:numclie>/'
    path('cliente/crear/', views.crear_cliente, name='crear_cliente'),
    path('cliente/editar/<str:numclie>/', views.editar_cliente, name='editar_cliente'),
    path('cliente/borrar/<str:numclie>/', views.borrar_cliente, name='borrar_cliente'),
    
    # La ruta dinámica debe ir al final de las rutas de 'cliente'
    path('cliente/<str:numclie>/', views.detalle_cliente, name='detalle_cliente'),


    # URLs para Casas (el orden aquí también es importante si tuvieras slugs o IDs similares)
    path('casas/', views.listar_casas, name='listar_casas'),
    path('casa/crear/', views.crear_casa, name='crear_casa'), # Mueve esta antes de la dinámica de casa
    path('casa/editar/<str:id_casa>/', views.editar_casa, name='editar_casa'),
    path('casa/borrar/<str:id_casa>/', views.borrar_casa, name='borrar_casa'),
    path('casa/<str:id_casa>/', views.detalle_casa, name='detalle_casa'), # Mueve esta al final de las rutas de 'casa'
]