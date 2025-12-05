from django.urls import path
from . import views

urlpatterns = [
    # --- INICIO ---
    path('', views.inicio, name='inicio'),

    # --- PROYECTOS ---
    path('proyectos/', views.lista_proyectos, name='lista_proyectos'),
    path('proyectos/nuevo/', views.crear_proyecto, name='crear_proyecto'),
    path('proyectos/editar/<int:id>/', views.editar_proyecto, name='editar_proyecto'),
    path('proyectos/eliminar/<int:id>/', views.eliminar_proyecto, name='eliminar_proyecto'),
    path('proyectos/<int:id>/', views.detalle_proyecto, name='detalle_proyecto'),

    # --- EMPLEADOS (¡Esta sección faltaba!) ---
    path('empleados/', views.lista_empleados, name='lista_empleados'),
    path('empleados/nuevo/', views.crear_empleado, name='crear_empleado'),
    path('empleados/editar/<int:id>/', views.editar_empleado, name='editar_empleado'),
    path('empleados/eliminar/<int:id>/', views.eliminar_empleado, name='eliminar_empleado'),

    # --- TAREAS ---
    path('tareas/', views.lista_tareas, name='lista_tareas'),
    # Crear tarea desde el menú (sin proyecto predefinido)
    path('tareas/nueva/', views.crear_tarea, name='crear_tarea_general'),
    # Crear tarea desde un proyecto específico
    path('proyectos/<int:proyecto_id>/tarea/nueva/', views.crear_tarea, name='crear_tarea'),
    
    path('tareas/editar/<int:id>/', views.editar_tarea, name='editar_tarea'),
    path('tareas/eliminar/<int:id>/', views.eliminar_tarea, name='eliminar_tarea'),
    path('tareas/<int:id>/', views.detalle_tarea, name='detalle_tarea'),

    # --- HITOS ---
    path('hitos/', views.lista_hitos, name='lista_hitos'),
    path('hitos/nuevo/', views.crear_hito, name='crear_hito_general'),
    path('proyectos/<int:proyecto_id>/hito/nuevo/', views.crear_hito, name='crear_hito'),
    
    path('hitos/editar/<int:id>/', views.editar_hito, name='editar_hito'),
    path('hitos/eliminar/<int:id>/', views.eliminar_hito, name='eliminar_hito'),

    # --- DOCUMENTOS ---
    path('documentos/', views.lista_documentos, name='lista_documentos'),
    path('documentos/nuevo/', views.crear_documento, name='crear_documento_general'),
    path('proyectos/<int:proyecto_id>/documento/nuevo/', views.crear_documento, name='crear_documento'),

    path('documentos/editar/<int:id>/', views.editar_documento, name='editar_documento'),
    path('documentos/eliminar/<int:id>/', views.eliminar_documento, name='eliminar_documento'),

    # --- ASIGNACIONES ---
    path('asignaciones/', views.lista_asignaciones, name='lista_asignaciones'),
    path('asignaciones/nueva/', views.crear_asignacion, name='crear_asignacion_general'),
    path('tareas/<int:tarea_id>/asignar/', views.crear_asignacion, name='crear_asignacion'),

    path('asignaciones/editar/<int:id>/', views.editar_asignacion, name='editar_asignacion'),
    path('asignaciones/eliminar/<int:id>/', views.eliminar_asignacion, name='eliminar_asignacion'),

    # --- COMENTARIOS ---
    path('comentarios/', views.lista_comentarios, name='lista_comentarios'),
    path('comentarios/nuevo/', views.crear_comentario, name='crear_comentario_general'),
    path('tareas/<int:tarea_id>/comentar/', views.crear_comentario, name='crear_comentario'),

    path('comentarios/editar/<int:id>/', views.editar_comentario, name='editar_comentario'),
    path('comentarios/eliminar/<int:id>/', views.eliminar_comentario, name='eliminar_comentario'),
]