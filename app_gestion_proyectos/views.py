from django.shortcuts import render, redirect, get_object_or_404
from .models import (
    Proyecto, Tarea, EmpleadoProyecto, Hito, Documento, AsignacionTarea, Comentario
)
from .forms import (
    ProyectoForm, TareaForm, EmpleadoProyectoForm, HitoForm, 
    DocumentoForm, AsignacionTareaForm, ComentarioForm
)

# --- INICIO ---
def inicio(request):
    proyectos_recientes = Proyecto.objects.order_by('-fecha_inicio')[:5]
    tareas_pendientes = Tarea.objects.exclude(estado_tarea='Completada').count()
    empleados_total = EmpleadoProyecto.objects.count()
    context = {
        'proyectos': proyectos_recientes,
        'total_tareas_pendientes': tareas_pendientes,
        'total_empleados': empleados_total
    }
    return render(request, 'inicio.html', context)

# --- PROYECTOS ---
def lista_proyectos(request):
    proyectos = Proyecto.objects.all()
    return render(request, 'proyectos/lista_proyectos.html', {'proyectos': proyectos})

def detalle_proyecto(request, id):
    proyecto = get_object_or_404(Proyecto, pk=id)
    return render(request, 'proyectos/detalle_proyecto.html', {
        'proyecto': proyecto, 
        'tareas': proyecto.tareas.all(), 
        'hitos': proyecto.hitos.all(),
        'documentos': proyecto.documentos.all()
    })

def crear_proyecto(request):
    if request.method == 'POST':
        form = ProyectoForm(request.POST)
        if form.is_valid():
            proyecto = form.save()
            return redirect('detalle_proyecto', id=proyecto.id_proyecto)
    else:
        form = ProyectoForm()
    return render(request, 'proyectos/form_proyecto.html', {'form': form, 'titulo': 'Nuevo Proyecto'})

def editar_proyecto(request, id):
    proyecto = get_object_or_404(Proyecto, pk=id)
    if request.method == 'POST':
        form = ProyectoForm(request.POST, instance=proyecto)
        if form.is_valid():
            form.save()
            return redirect('detalle_proyecto', id=proyecto.id_proyecto)
    else:
        form = ProyectoForm(instance=proyecto)
    return render(request, 'proyectos/form_proyecto.html', {'form': form, 'titulo': 'Editar Proyecto'})

def eliminar_proyecto(request, id):
    proyecto = get_object_or_404(Proyecto, pk=id)
    if request.method == 'POST':
        proyecto.delete()
        return redirect('lista_proyectos')
    return render(request, 'confirmar_eliminar.html', {'objeto': proyecto, 'tipo': 'Proyecto'})


# --- TAREAS ---
def crear_tarea(request, proyecto_id=None):
    proyecto = None
    initial_data = {}
    
    if proyecto_id:
        proyecto = get_object_or_404(Proyecto, pk=proyecto_id)
        initial_data = {'id_proyecto': proyecto}

    if request.method == 'POST':
        form = TareaForm(request.POST)
        if form.is_valid():
            form.save()
            # CAMBIO: Siempre ir a la lista de tareas
            return redirect('lista_tareas')
    else:
        form = TareaForm(initial=initial_data)

    return render(request, 'tareas/form_tarea.html', {
        'form': form, 
        'titulo': 'Nueva Tarea', 
        'proyecto': proyecto
    })

def editar_tarea(request, id):
    tarea = get_object_or_404(Tarea, pk=id)
    if request.method == 'POST':
        form = TareaForm(request.POST, instance=tarea)
        if form.is_valid():
            form.save()
            # CAMBIO: Siempre volver a la lista de tareas
            return redirect('lista_tareas')
    else:
        form = TareaForm(instance=tarea)
    return render(request, 'tareas/form_tarea.html', {'form': form, 'titulo': 'Editar Tarea'})

def eliminar_tarea(request, id):
    tarea = get_object_or_404(Tarea, pk=id)
    if request.method == 'POST':
        tarea.delete()
        return redirect('lista_tareas')
    return render(request, 'confirmar_eliminar.html', {'objeto': tarea, 'tipo': 'Tarea'})

def detalle_tarea(request, id):
    tarea = get_object_or_404(Tarea, pk=id)
    return render(request, 'tareas/detalle_tarea.html', {
        'tarea': tarea,
        'asignaciones': tarea.asignaciones.all(),
        'comentarios': tarea.comentarios.all()
    })

def lista_tareas(request):
    tareas = Tarea.objects.all()
    return render(request, 'tareas/lista_tareas.html', {'tareas': tareas})


# --- EMPLEADOS ---
def lista_empleados(request):
    empleados = EmpleadoProyecto.objects.all()
    return render(request, 'empleados/lista_empleados.html', {'empleados': empleados})

def crear_empleado(request):
    if request.method == 'POST':
        form = EmpleadoProyectoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_empleados')
    else:
        form = EmpleadoProyectoForm()
    return render(request, 'empleados/form_empleado.html', {'form': form, 'titulo': 'Nuevo Empleado'})

def editar_empleado(request, id):
    empleado = get_object_or_404(EmpleadoProyecto, pk=id)
    if request.method == 'POST':
        form = EmpleadoProyectoForm(request.POST, instance=empleado)
        if form.is_valid():
            form.save()
            return redirect('lista_empleados')
    else:
        form = EmpleadoProyectoForm(instance=empleado)
    return render(request, 'empleados/form_empleado.html', {'form': form, 'titulo': 'Editar Empleado'})

def eliminar_empleado(request, id):
    empleado = get_object_or_404(EmpleadoProyecto, pk=id)
    if request.method == 'POST':
        empleado.delete()
        return redirect('lista_empleados')
    return render(request, 'confirmar_eliminar.html', {'objeto': empleado, 'tipo': 'Empleado'})


# --- HITOS ---
def crear_hito(request, proyecto_id=None):
    proyecto = None
    initial_data = {}
    if proyecto_id:
        proyecto = get_object_or_404(Proyecto, pk=proyecto_id)
        initial_data = {'id_proyecto': proyecto}

    if request.method == 'POST':
        form = HitoForm(request.POST)
        if form.is_valid():
            form.save()
            # CAMBIO: Siempre ir a la lista de hitos
            return redirect('lista_hitos')
    else:
        form = HitoForm(initial=initial_data)
    return render(request, 'hitos/form_hito.html', {'form': form, 'titulo': 'Nuevo Hito'})

def editar_hito(request, id):
    hito = get_object_or_404(Hito, pk=id)
    if request.method == 'POST':
        form = HitoForm(request.POST, instance=hito)
        if form.is_valid():
            form.save()
            # CAMBIO: Siempre volver a la lista de hitos
            return redirect('lista_hitos')
    else:
        form = HitoForm(instance=hito)
    return render(request, 'hitos/form_hito.html', {'form': form, 'titulo': 'Editar Hito'})

def eliminar_hito(request, id):
    hito = get_object_or_404(Hito, pk=id)
    if request.method == 'POST':
        hito.delete()
        return redirect('lista_hitos')
    return render(request, 'confirmar_eliminar.html', {'objeto': hito, 'tipo': 'Hito'})

def lista_hitos(request):
    hitos = Hito.objects.all()
    return render(request, 'hitos/lista_hitos.html', {'hitos': hitos})


# --- DOCUMENTOS ---
def crear_documento(request, proyecto_id=None):
    proyecto = None
    initial_data = {}
    if proyecto_id:
        proyecto = get_object_or_404(Proyecto, pk=proyecto_id)
        initial_data = {'id_proyecto': proyecto}

    if request.method == 'POST':
        form = DocumentoForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            # CAMBIO: Siempre ir a la lista de documentos
            return redirect('lista_documentos')
    else:
        form = DocumentoForm(initial=initial_data)
    return render(request, 'documentos/form_documento.html', {'form': form, 'titulo': 'Subir Documento'})

def editar_documento(request, id):
    doc = get_object_or_404(Documento, pk=id)
    if request.method == 'POST':
        form = DocumentoForm(request.POST, request.FILES, instance=doc)
        if form.is_valid():
            form.save()
            return redirect('lista_documentos')
    else:
        form = DocumentoForm(instance=doc)
    return render(request, 'documentos/form_documento.html', {'form': form, 'titulo': 'Editar Documento'})

def eliminar_documento(request, id):
    doc = get_object_or_404(Documento, pk=id)
    if request.method == 'POST':
        doc.delete()
        return redirect('lista_documentos')
    return render(request, 'confirmar_eliminar.html', {'objeto': doc, 'tipo': 'Documento'})

def lista_documentos(request):
    documentos = Documento.objects.all()
    return render(request, 'documentos/lista_documentos.html', {'documentos': documentos})


# --- ASIGNACIONES ---
def crear_asignacion(request, tarea_id=None):
    tarea = None
    initial_data = {}
    if tarea_id:
        tarea = get_object_or_404(Tarea, pk=tarea_id)
        initial_data = {'id_tarea': tarea}

    if request.method == 'POST':
        form = AsignacionTareaForm(request.POST)
        if form.is_valid():
            form.save()
            # CAMBIO: Siempre ir a la lista de asignaciones
            return redirect('lista_asignaciones')
    else:
        form = AsignacionTareaForm(initial=initial_data)
    return render(request, 'asignaciones/form_asignacion.html', {'form': form, 'titulo': 'Asignar Empleado'})

def editar_asignacion(request, id):
    asignacion = get_object_or_404(AsignacionTarea, pk=id)
    if request.method == 'POST':
        form = AsignacionTareaForm(request.POST, instance=asignacion)
        if form.is_valid():
            form.save()
            return redirect('lista_asignaciones')
    else:
        form = AsignacionTareaForm(instance=asignacion)
    return render(request, 'asignaciones/form_asignacion.html', {'form': form, 'titulo': 'Editar Asignación'})

def eliminar_asignacion(request, id):
    asignacion = get_object_or_404(AsignacionTarea, pk=id)
    if request.method == 'POST':
        asignacion.delete()
        return redirect('lista_asignaciones')
    return render(request, 'confirmar_eliminar.html', {'objeto': asignacion, 'tipo': 'Asignación'})

def lista_asignaciones(request):
    asignaciones = AsignacionTarea.objects.all()
    return render(request, 'asignaciones/lista_asignaciones.html', {'asignaciones': asignaciones})


# --- COMENTARIOS ---
def crear_comentario(request, tarea_id=None):
    tarea = None
    initial_data = {}
    if tarea_id:
        tarea = get_object_or_404(Tarea, pk=tarea_id)
        initial_data = {'id_tarea': tarea}

    if request.method == 'POST':
        form = ComentarioForm(request.POST)
        if form.is_valid():
            form.save()
            # CAMBIO: Siempre ir a la lista de comentarios
            return redirect('lista_comentarios')
    else:
        form = ComentarioForm(initial=initial_data)
    return render(request, 'comentarios/form_comentario.html', {'form': form, 'titulo': 'Agregar Comentario'})

def editar_comentario(request, id):
    comentario = get_object_or_404(Comentario, pk=id)
    if request.method == 'POST':
        form = ComentarioForm(request.POST, instance=comentario)
        if form.is_valid():
            form.save()
            return redirect('lista_comentarios')
    else:
        form = ComentarioForm(instance=comentario)
    return render(request, 'comentarios/form_comentario.html', {'form': form, 'titulo': 'Editar Comentario'})

def eliminar_comentario(request, id):
    comentario = get_object_or_404(Comentario, pk=id)
    if request.method == 'POST':
        comentario.delete()
        return redirect('lista_comentarios')
    return render(request, 'confirmar_eliminar.html', {'objeto': comentario, 'tipo': 'Comentario'})

def lista_comentarios(request):
    comentarios = Comentario.objects.all()
    return render(request, 'comentarios/lista_comentarios.html', {'comentarios': comentarios})