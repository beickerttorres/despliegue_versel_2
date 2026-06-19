from django import forms
from django.db import models

from .models import Task


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['titulo', 'descripcion', 'proyecto', 'asignado_a', 'estado', 'prioridad', 'fecha_vencimiento']
        widgets = {
            'titulo': forms.TextInput(attrs={'class': 'form-control'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'proyecto': forms.Select(attrs={'class': 'form-select'}),
            'asignado_a': forms.Select(attrs={'class': 'form-select'}),
            'estado': forms.Select(attrs={'class': 'form-select'}),
            'prioridad': forms.Select(attrs={'class': 'form-select'}),
            'fecha_vencimiento': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        }

    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)
        if user:
            profile = getattr(user, 'profile', None)
            if not (profile and profile.rol == 'admin'):
                self.fields['asignado_a'].queryset = user.__class__.objects.filter(
                    models.Q(pk=user.pk) | models.Q(projects__creador=user)
                ).distinct()
