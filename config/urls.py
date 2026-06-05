from django.contrib import admin
from django.urls import path, include
from django.views.generic import TemplateView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('interviews.urls')),
    path('', TemplateView.as_view(template_name='index.html')),
    path('interview', TemplateView.as_view(template_name='interview.html')),
    path('results', TemplateView.as_view(template_name='results.html')),
]