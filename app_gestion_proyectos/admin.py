from django.contrib import admin

from .models import (
    Proyecto, 
    Tarea, 
    EmpleadoProyecto, 
    AsignacionTarea, 
    Hito, 
    Documento, 
    Comentario
)

@admin.register(EmpleadoProyecto)
class EmpleadoProyectoAdmin(admin.ModelAdmin):
    list_display = ('id_empleado', 'nombre', 'apellido', 'cargo', 'email')
    search_fields = ('nombre', 'apellido', 'email')

@admin.register(Proyecto)
class ProyectoAdmin(admin.ModelAdmin):
    list_display = ('id_proyecto', 'nombre_proyecto', 'fecha_inicio', 'estado_proyecto', 'presupuesto', 'id_gerente')
    list_filter = ('estado_proyecto', 'fecha_inicio')
    search_fields = ('nombre_proyecto',)

@admin.register(Tarea)
class TareaAdmin(admin.ModelAdmin):
    list_display = ('id_tarea', 'nombre_tarea', 'prioridad', 'estado_tarea', 'id_proyecto', 'id_asignado')
    list_filter = ('prioridad', 'estado_tarea', 'id_proyecto')
    search_fields = ('nombre_tarea',)

@admin.register(AsignacionTarea)
class AsignacionTareaAdmin(admin.ModelAdmin):
    list_display = ('id_asignacion', 'id_tarea', 'id_empleado', 'fecha_entrega', 'progreso')
    list_filter = ('fecha_entrega',)

@admin.register(Hito)
class HitoAdmin(admin.ModelAdmin):
    list_display = ('id_hito', 'nombre_hito', 'fecha_estimada', 'estado_hito', 'id_proyecto')
    list_filter = ('estado_hito', 'id_proyecto')

@admin.register(Documento)
class DocumentoAdmin(admin.ModelAdmin):
    list_display = ('id_documento', 'nombre_documento', 'tipo_documento', 'version', 'id_proyecto')
    list_filter = ('tipo_documento', 'id_proyecto')

@admin.register(Comentario)
class ComentarioAdmin(admin.ModelAdmin):
    list_display = ('id_comentario', 'id_tarea', 'id_empleado', 'fecha_comentario')
    search_fields = ('texto_comentario',)