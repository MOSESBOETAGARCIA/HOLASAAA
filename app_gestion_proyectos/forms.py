from django import forms
from .models import (
    Proyecto, 
    Tarea, 
    EmpleadoProyecto, 
    AsignacionTarea, 
    Hito, 
    Documento, 
    Comentario
)

class ProyectoForm(forms.ModelForm):
    class Meta:
        model = Proyecto
        fields = '__all__'
        widgets = {
            'fecha_inicio': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'fecha_fin_estimada': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'descripcion': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
            'nombre_proyecto': forms.TextInput(attrs={'class': 'form-control'}),
            'estado_proyecto': forms.TextInput(attrs={'class': 'form-control'}),
            'presupuesto': forms.NumberInput(attrs={'class': 'form-control'}),
            'id_gerente': forms.Select(attrs={'class': 'form-select'}),
        }

class TareaForm(forms.ModelForm):
    class Meta:
        model = Tarea
        fields = '__all__'
        widgets = {
            'fecha_inicio': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'fecha_fin_estimada': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'descripcion': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
            'nombre_tarea': forms.TextInput(attrs={'class': 'form-control'}),
            'estado_tarea': forms.TextInput(attrs={'class': 'form-control'}),
            'prioridad': forms.TextInput(attrs={'class': 'form-control'}),
            'id_proyecto': forms.Select(attrs={'class': 'form-select'}), # Ocultar si se asigna automático
            'id_asignado': forms.Select(attrs={'class': 'form-select'}),
        }

class EmpleadoProyectoForm(forms.ModelForm):
    class Meta:
        model = EmpleadoProyecto
        fields = '__all__'
        widgets = {
            'fecha_contratacion': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'apellido': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'telefono': forms.TextInput(attrs={'class': 'form-control'}),
            'cargo': forms.TextInput(attrs={'class': 'form-control'}),
            'salario': forms.NumberInput(attrs={'class': 'form-control'}),
            'habilidades': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
        }

class HitoForm(forms.ModelForm):
    class Meta:
        model = Hito
        fields = '__all__'
        widgets = {
            'fecha_estimada': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'fecha_completado': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'nombre_hito': forms.TextInput(attrs={'class': 'form-control'}),
            'descripcion': forms.Textarea(attrs={'rows': 2, 'class': 'form-control'}),
            'estado_hito': forms.TextInput(attrs={'class': 'form-control'}),
            'id_proyecto': forms.Select(attrs={'class': 'form-select'}),
            'responsable': forms.Select(attrs={'class': 'form-select'}),
        }

class DocumentoForm(forms.ModelForm):
    class Meta:
        model = Documento
        fields = '__all__'
        widgets = {
            # datetime-local permite fecha y hora
            'fecha_subida': forms.DateTimeInput(attrs={'type': 'datetime-local', 'class': 'form-control'}),
            'nombre_documento': forms.TextInput(attrs={'class': 'form-control'}),
            'tipo_documento': forms.TextInput(attrs={'class': 'form-control'}),
            'url_documento': forms.TextInput(attrs={'class': 'form-control'}),
            'version': forms.TextInput(attrs={'class': 'form-control'}),
            'id_proyecto': forms.Select(attrs={'class': 'form-select'}),
            'id_autor_documento': forms.Select(attrs={'class': 'form-select'}),
        }

class AsignacionTareaForm(forms.ModelForm):
    class Meta:
        model = AsignacionTarea
        fields = '__all__'
        widgets = {
            'fecha_asignacion': forms.DateTimeInput(attrs={'type': 'datetime-local', 'class': 'form-control'}),
            'fecha_entrega': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'progreso': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 100}),
            'comentarios': forms.Textarea(attrs={'rows': 2, 'class': 'form-control'}),
            'id_tarea': forms.Select(attrs={'class': 'form-select'}),
            'id_empleado': forms.Select(attrs={'class': 'form-select'}),
        }

class ComentarioForm(forms.ModelForm):
    class Meta:
        model = Comentario
        fields = '__all__'
        widgets = {
            'fecha_comentario': forms.DateTimeInput(attrs={'type': 'datetime-local', 'class': 'form-control'}),
            'texto_comentario': forms.Textarea(attrs={'rows': 2, 'class': 'form-control'}),
            'id_tarea': forms.Select(attrs={'class': 'form-select'}),
            'id_empleado': forms.Select(attrs={'class': 'form-select'}),
            'id_documento_adjunto': forms.Select(attrs={'class': 'form-select'}),
        }