# backend_agencia/urls.py

from django.contrib import admin
from django.urls import path, include

# 1. IMPORTACIONES NECESARIAS para servir archivos MEDIA y STATIC en desarrollo
from django.conf import settings
from django.conf.urls.static import static 

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('app_clientes.urls')),
]

# 2. CONFIGURACIÓN DE MEDIA (¡SOLO PARA DEBUG=True!)
# Esto le dice a Django que maneje las peticiones que empiecen con /media/
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)