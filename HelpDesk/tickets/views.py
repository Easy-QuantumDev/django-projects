from django.shortcuts import render
from django.views.generic import TemplateView,CreateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from .froms import TicketForm
from .models import Ticket

def home(req):
    return render(req,'home.html')

class DashboardView(LoginRequiredMixin,TemplateView):
    template_name = 'dashboard.html'
    def get_context_data(self, **kwargs):
        context= super().get_context_data(**kwargs)
        
        tickets = Ticket.objects.filter(owner=self.request.user)    
        context['total_tickets'] = tickets.count()
        context['open_tickets'] = tickets.filter(status='open').count()
        context['closed_tickets'] = tickets.filter(status='closed' ).count()
        context['in_progress_tickets'] = tickets.filter(status='in_progress' ).count()
        context['resolved_tickets'] = tickets.filter(status='resolved').count()
        context['recent_tickets'] = tickets.order_by('-created_at')[:5]
        
        
         
        return context
class CreateTicket(CreateView) :
    template_name ='create-ticket.html'
    model =   Ticket
    form_class = TicketForm
    success_url = reverse_lazy('tickets:dashboard')
    def form_valid(self, form):
        form.instance.owner = self.request.user
        form.instance.status = 'open'
        
        return super().form_valid(form)
# Create your views here.
