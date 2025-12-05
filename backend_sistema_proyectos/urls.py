from django.contrib import admin
from django.urls import path, include # <--- ¡IMPORTANTE: agregar include!

urlpatterns = [
    path('admin/', admin.site.urls),
    # Esto le dice a Django: "Para la página principal, usa las URLs de mi app"
    path('', include('app_gestion_proyectos.urls')), 
]