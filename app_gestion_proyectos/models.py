from django.db import models

class EmpleadoProyecto(models.Model):
    id_empleado = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    telefono = models.CharField(max_length=20)
    cargo = models.CharField(max_length=50)
    fecha_contratacion = models.DateField()
    salario = models.DecimalField(max_digits=10, decimal_places=2)
    habilidades = models.TextField()

    def __str__(self):
        return f"{self.nombre} {self.apellido} - {self.cargo}"

    class Meta:
        verbose_name = "Empleado de Proyecto"
        verbose_name_plural = "Empleados de Proyecto"


class Proyecto(models.Model):
    id_proyecto = models.AutoField(primary_key=True)
    nombre_proyecto = models.CharField(max_length=255)
    descripcion = models.TextField()
    fecha_inicio = models.DateField()
    fecha_fin_estimada = models.DateField()
    estado_proyecto = models.CharField(max_length=50)
    presupuesto = models.DecimalField(max_digits=15, decimal_places=2)
    # Relación: Proyecto (id_gerente) -> Empleado_Proyecto
    id_gerente = models.ForeignKey(EmpleadoProyecto, on_delete=models.SET_NULL, null=True, related_name='proyectos_gerenciados')

    def __str__(self):
        return self.nombre_proyecto


class Tarea(models.Model):
    id_tarea = models.AutoField(primary_key=True)
    nombre_tarea = models.CharField(max_length=255)
    descripcion = models.TextField()
    fecha_inicio = models.DateField()
    fecha_fin_estimada = models.DateField()
    estado_tarea = models.CharField(max_length=50)
    prioridad = models.CharField(max_length=20)
    # Relación: Tarea (id_proyecto) -> Proyecto
    id_proyecto = models.ForeignKey(Proyecto, on_delete=models.CASCADE, related_name='tareas')
    # Relación: Tarea (id_asignado) -> Empleado_Proyecto
    id_asignado = models.ForeignKey(EmpleadoProyecto, on_delete=models.SET_NULL, null=True, related_name='tareas_asignadas')

    def __str__(self):
        return f"{self.nombre_tarea} ({self.prioridad})"


class AsignacionTarea(models.Model):
    id_asignacion = models.AutoField(primary_key=True)
    # Relación: Asignacion_Tarea (id_tarea) -> Tarea
    id_tarea = models.ForeignKey(Tarea, on_delete=models.CASCADE, related_name='asignaciones')
    # Relación: Asignacion_Tarea (id_empleado) -> Empleado_Proyecto
    id_empleado = models.ForeignKey(EmpleadoProyecto, on_delete=models.CASCADE, related_name='asignaciones_historial')
    fecha_asignacion = models.DateTimeField()
    fecha_entrega = models.DateField()
    progreso = models.IntegerField(help_text="Porcentaje de progreso (0-100)")
    comentarios = models.TextField()

    def __str__(self):
        return f"Asignación #{self.id_asignacion} - {self.id_tarea}"

    class Meta:
        verbose_name = "Asignación de Tarea"
        verbose_name_plural = "Asignaciones de Tareas"


class Hito(models.Model):
    id_hito = models.AutoField(primary_key=True)
    nombre_hito = models.CharField(max_length=255)
    fecha_estimada = models.DateField()
    fecha_completado = models.DateField(null=True, blank=True)
    descripcion = models.TextField()
    # Relación: Hito (id_proyecto) -> Proyecto
    id_proyecto = models.ForeignKey(Proyecto, on_delete=models.CASCADE, related_name='hitos')
    estado_hito = models.CharField(max_length=50)
    # Relación: Hito (responsable) -> Empleado_Proyecto
    responsable = models.ForeignKey(EmpleadoProyecto, on_delete=models.SET_NULL, null=True, related_name='hitos_responsable')

    def __str__(self):
        return self.nombre_hito


class Documento(models.Model):
    id_documento = models.AutoField(primary_key=True)
    nombre_documento = models.CharField(max_length=255)
    tipo_documento = models.CharField(max_length=50)
    fecha_subida = models.DateTimeField()
    url_documento = models.CharField(max_length=255)
    # Relación: Documento (id_proyecto) -> Proyecto
    id_proyecto = models.ForeignKey(Proyecto, on_delete=models.CASCADE, related_name='documentos')
    # Relación: Documento (id_autor_documento) -> Empleado_Proyecto
    id_autor_documento = models.ForeignKey(EmpleadoProyecto, on_delete=models.SET_NULL, null=True, related_name='documentos_subidos')
    version = models.CharField(max_length=10)

    def __str__(self):
        return f"{self.nombre_documento} (v{self.version})"


class Comentario(models.Model):
    id_comentario = models.AutoField(primary_key=True)
    # Relación: Comentario (id_tarea) -> Tarea
    id_tarea = models.ForeignKey(Tarea, on_delete=models.CASCADE, related_name='comentarios')
    # Relación: Comentario (id_empleado) -> Empleado_Proyecto
    id_empleado = models.ForeignKey(EmpleadoProyecto, on_delete=models.CASCADE, related_name='comentarios_realizados')
    fecha_comentario = models.DateTimeField()
    texto_comentario = models.TextField()
    # Relación: Comentario (id_documento_adjunto) -> Documento
    id_documento_adjunto = models.ForeignKey(Documento, on_delete=models.SET_NULL, null=True, blank=True, related_name='comentarios_asociados')

    def __str__(self):
        return f"Comentario #{self.id_comentario} en {self.id_tarea}"