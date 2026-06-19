from django.contrib import admin
from django.urls import path, include

from tasks.views import DashboardView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')),
    path('projects/', include('projects.urls')),
    path('tasks/', include('tasks.urls')),
    path('', DashboardView.as_view(), name='dashboard'),
]
