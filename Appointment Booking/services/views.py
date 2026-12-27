from django.shortcuts import render
from django.views.generic import ListView,DetailView
from .models import Services
from django.contrib.auth.mixins import LoginRequiredMixin


class ListServices(LoginRequiredMixin,ListView):
    template_name = 'service-list.html'
    model = Services
    context_object_name = "services"
    def get_queryset(self):
        return Services.objects.filter(is_active=True).order_by('title')
    
class DetailService(LoginRequiredMixin,DetailView):
    model = Services
    context_object_name = 'service'
    template_name='detail-service.html'
    queryset = Services.objects.filter(is_active=True)
    
# Create your views here.
