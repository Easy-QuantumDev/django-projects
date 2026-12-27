from django.shortcuts import render
from django.views.generic import CreateView,TemplateView
from django.urls import reverse_lazy
from .forms import RegistrationForm
from django.contrib.auth.views import LoginView
from django.contrib.auth.mixins import LoginRequiredMixin

class RegistrationFormView(CreateView):
    form_class = RegistrationForm
    template_name = 'register.html'
    success_url = reverse_lazy("/")

class LoginFormView(LoginView):
    template_name = 'login.html'
    success_url = reverse_lazy("/")



class DashboardView(LoginRequiredMixin,TemplateView):
    template_name = 'dashboard.html'
    

# Create your views here.
