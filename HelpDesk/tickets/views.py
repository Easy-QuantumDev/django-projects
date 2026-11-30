from django.shortcuts import render
from django.views.generic import TemplateView,CreateView,ListView,DetailView    
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from .froms import TicketForm
from .models import Category, Ticket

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
class CreateTicket(LoginRequiredMixin,CreateView) :
    template_name ='create_ticket.html'
    model =   Ticket
    form_class = TicketForm
    success_url = reverse_lazy('tickets:dashboard')
    def form_valid(self, form):
        form.instance.owner = self.request.user
        form.instance.status = 'open'
        
        return super().form_valid(form)


class ListTicketView(LoginRequiredMixin,ListView):
    model = Ticket

    template_name = 'list-tickets.html'

    context_object_name = 'tickets'
    def get_queryset(self):
        
        queryset = Ticket.objects.filter(owner=self.request.user)
        
        search = self.request.GET.get("search")
        
        status = self.request.GET.get("status")
        
        category = self.request.GET.get("category")
        
        priority = self.request.GET.get("priority")
        
        if search :
            queryset = queryset.filter(title__icontains=search)
        
        
        if category :
            queryset = queryset.filter(category_id=category)
        
        
        if status :
            queryset = queryset.filter(status=status)
        
        
        if priority :
            queryset = queryset.filter(priority=priority)
        
        return queryset.order_by('-created_at')    
    
    def get_context_data(self, **kwargs):

        context= super().get_context_data(**kwargs)

        context['categories'] =Category.objects.all()

        context['search'] = self.request.GET.get("search",'')

        context['selected_category'] = self.request.GET.get("category",'')

        context['selected_status'] = self.request.GET.get("status",'')

        context['selected_priority'] = self.request.GET.get("priority",'')

        return context
    
    
class DetailTicketView(LoginRequiredMixin,DetailView):
    template_name = 'ticket-detail.html'
    model = Ticket
    context_object_name = 'ticket'
    def get_queryset(self):
        return Ticket.objects.filter(owner =self.request.user )
