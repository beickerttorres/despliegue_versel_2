from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.db.models import Q
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView, TemplateView

from .forms import TaskForm
from .models import Task
from projects.models import Project


class DashboardView(LoginRequiredMixin, TemplateView):
    template_name = 'dashboard.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        user = self.request.user
        profile = getattr(user, 'profile', None)
        is_admin = profile and profile.rol == 'admin'

        if is_admin:
            tasks = Task.objects.all()
            projects = Project.objects.all()
        else:
            tasks = Task.objects.filter(
                Q(proyecto__creador=user) | Q(asignado_a=user)
            )
            projects = Project.objects.filter(creador=user)

        ctx['tareas_pendientes'] = tasks.filter(estado='pendiente').count()
        ctx['tareas_en_progreso'] = tasks.filter(estado='en_progreso').count()
        ctx['tareas_completadas'] = tasks.filter(estado='completada').count()
        ctx['total_proyectos'] = projects.count()
        ctx['ultimas_tareas'] = tasks.order_by('-created_at')[:5]
        return ctx


class TaskListView(LoginRequiredMixin, ListView):
    model = Task
    template_name = 'tasks/task_list.html'
    context_object_name = 'tasks'
    paginate_by = 15

    def get_queryset(self):
        user = self.request.user
        profile = getattr(user, 'profile', None)
        qs = Task.objects.all() if (profile and profile.rol == 'admin') else Task.objects.filter(
            Q(proyecto__creador=user) | Q(asignado_a=user)
        )

        estado = self.request.GET.get('estado')
        prioridad = self.request.GET.get('prioridad')
        proyecto = self.request.GET.get('proyecto')
        search = self.request.GET.get('q')

        if estado:
            qs = qs.filter(estado=estado)
        if prioridad:
            qs = qs.filter(prioridad=prioridad)
        if proyecto:
            qs = qs.filter(proyecto_id=proyecto)
        if search:
            qs = qs.filter(
                Q(titulo__icontains=search) | Q(descripcion__icontains=search)
            )

        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['estado_actual'] = self.request.GET.get('estado', '')
        ctx['prioridad_actual'] = self.request.GET.get('prioridad', '')
        ctx['proyecto_actual'] = self.request.GET.get('proyecto', '')
        ctx['search_actual'] = self.request.GET.get('q', '')
        user = self.request.user
        profile = getattr(user, 'profile', None)
        if profile and profile.rol == 'admin':
            ctx['proyectos'] = Project.objects.all()
        else:
            ctx['proyectos'] = Project.objects.filter(creador=user)
        return ctx


class TaskDetailView(LoginRequiredMixin, DetailView):
    model = Task
    template_name = 'tasks/task_detail.html'
    context_object_name = 'task'


class TaskCreateView(LoginRequiredMixin, SuccessMessageMixin, CreateView):
    model = Task
    form_class = TaskForm
    template_name = 'tasks/task_form.html'
    success_message = 'Tarea creada correctamente.'

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['user'] = self.request.user
        return kwargs

    def get_initial(self):
        initial = super().get_initial()
        proyecto_id = self.request.GET.get('proyecto')
        if proyecto_id:
            initial['proyecto'] = proyecto_id
        return initial

    def get_success_url(self):
        return reverse_lazy('tasks:detail', kwargs={'pk': self.object.pk})


class TaskUpdateView(LoginRequiredMixin, SuccessMessageMixin, UpdateView):
    model = Task
    form_class = TaskForm
    template_name = 'tasks/task_form.html'
    success_message = 'Tarea actualizada correctamente.'

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['user'] = self.request.user
        return kwargs

    def get_success_url(self):
        return reverse_lazy('tasks:detail', kwargs={'pk': self.object.pk})


class TaskDeleteView(LoginRequiredMixin, SuccessMessageMixin, DeleteView):
    model = Task
    template_name = 'tasks/task_confirm_delete.html'
    success_message = 'Tarea eliminada correctamente.'
    success_url = reverse_lazy('tasks:list')
