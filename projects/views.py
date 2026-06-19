from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from .forms import ProjectForm
from .models import Project


class ProjectListView(LoginRequiredMixin, ListView):
    model = Project
    template_name = 'projects/project_list.html'
    context_object_name = 'projects'
    paginate_by = 10

    def get_queryset(self):
        user = self.request.user
        profile = getattr(user, 'profile', None)
        if profile and profile.rol == 'admin':
            return Project.objects.all()
        return Project.objects.filter(creador=user)


class ProjectDetailView(LoginRequiredMixin, DetailView):
    model = Project
    template_name = 'projects/project_detail.html'
    context_object_name = 'project'

    def get_queryset(self):
        user = self.request.user
        profile = getattr(user, 'profile', None)
        if profile and profile.rol == 'admin':
            return Project.objects.all()
        return Project.objects.filter(creador=user)


class ProjectCreateView(LoginRequiredMixin, SuccessMessageMixin, CreateView):
    model = Project
    form_class = ProjectForm
    template_name = 'projects/project_form.html'
    success_message = 'Proyecto creado correctamente.'
    success_url = reverse_lazy('projects:list')

    def form_valid(self, form):
        form.instance.creador = self.request.user
        return super().form_valid(form)


class ProjectUpdateView(LoginRequiredMixin, UserPassesTestMixin, SuccessMessageMixin, UpdateView):
    model = Project
    form_class = ProjectForm
    template_name = 'projects/project_form.html'
    success_message = 'Proyecto actualizado correctamente.'
    success_url = reverse_lazy('projects:list')

    def test_func(self):
        project = self.get_object()
        profile = getattr(self.request.user, 'profile', None)
        return project.creador == self.request.user or (profile and profile.rol == 'admin')


class ProjectDeleteView(LoginRequiredMixin, UserPassesTestMixin, SuccessMessageMixin, DeleteView):
    model = Project
    template_name = 'projects/project_confirm_delete.html'
    success_message = 'Proyecto eliminado correctamente.'
    success_url = reverse_lazy('projects:list')

    def test_func(self):
        project = self.get_object()
        profile = getattr(self.request.user, 'profile', None)
        return project.creador == self.request.user or (profile and profile.rol == 'admin')
