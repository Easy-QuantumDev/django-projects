from django.shortcuts import render, redirect
from .froms import TicketAssignmentForm 
from django.views.generic import (
    TemplateView,
    CreateView,
    ListView,
    DetailView,
    UpdateView,
    DeleteView
)

from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin

from django.urls import reverse_lazy

from .froms import TicketForm, ReplyForm, TicketStatusForm

from .models import Category, Ticket


# =========================
# General Views
# =========================

def home(req):
    return render(req, 'home.html')


# =========================
# Customer Views
# =========================

class DashboardView(LoginRequiredMixin, TemplateView):
    template_name = 'dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        tickets = Ticket.objects.filter(owner=self.request.user)

        context['total_tickets'] = tickets.count()
        context['open_tickets'] = tickets.filter(status='open').count()
        context['closed_tickets'] = tickets.filter(status='closed').count()
        context['in_progress_tickets'] = tickets.filter(
            status='in_progress'
        ).count()
        context['resolved_tickets'] = tickets.filter(
            status='resolved'
        ).count()

        context['recent_tickets'] = tickets.order_by('-created_at')[:5]

        return context


class CreateTicket(LoginRequiredMixin, CreateView):
    template_name = 'create_ticket.html'
    model = Ticket
    form_class = TicketForm
    success_url = reverse_lazy('tickets:dashboard')

    def form_valid(self, form):
        form.instance.owner = self.request.user
        form.instance.status = 'open'

        return super().form_valid(form)


class ListTicketView(LoginRequiredMixin, ListView):
    model = Ticket
    template_name = 'list-tickets.html'
    context_object_name = 'tickets'

    def get_queryset(self):
        queryset = Ticket.objects.filter(owner=self.request.user)

        search = self.request.GET.get('search')
        status = self.request.GET.get('status')
        category = self.request.GET.get('category')
        priority = self.request.GET.get('priority')

        if search:
            queryset = queryset.filter(title__icontains=search)

        if category:
            queryset = queryset.filter(category_id=category)

        if status:
            queryset = queryset.filter(status=status)

        if priority:
            queryset = queryset.filter(priority=priority)

        return queryset.order_by('-created_at')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['categories'] = Category.objects.all()

        context['search'] = self.request.GET.get('search', '')
        context['selected_category'] = self.request.GET.get('category', '')
        context['selected_status'] = self.request.GET.get('status', '')
        context['selected_priority'] = self.request.GET.get('priority', '')

        return context


class DetailTicketView(LoginRequiredMixin, DetailView):
    template_name = 'ticket-detail.html'
    model = Ticket
    context_object_name = 'ticket'

    def get_queryset(self):
        return Ticket.objects.filter(owner=self.request.user)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['reply_form'] = ReplyForm()

        return context

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()

        form = ReplyForm(request.POST)

        if form.is_valid():
            reply = form.save(commit=False)

            reply.ticket = self.object
            reply.user = request.user

            reply.save()

            return redirect(
                'tickets:detail-ticket',
                pk=self.object.pk
            )

        context = self.get_context_data()
        context['reply_form'] = form

        return self.render_to_response(context)


class UpdateTicketView(LoginRequiredMixin, UpdateView):
    model = Ticket
    template_name = 'update-ticket.html'
    context_object_name = 'ticket'
    form_class = TicketForm

    def get_queryset(self):
        return Ticket.objects.filter(owner=self.request.user)

    def get_success_url(self):
        return reverse_lazy(
            'tickets:detail-ticket',
            kwargs={'pk': self.object.pk}
        )


class DeleteTicket(LoginRequiredMixin, DeleteView):
    model = Ticket
    success_url = reverse_lazy('tickets:list-ticket')

    def get_queryset(self):
        return Ticket.objects.filter(owner=self.request.user)


# =========================
# Support Permission
# =========================

class SupportRequiredMixin(UserPassesTestMixin):

    def test_func(self):
        user = self.request.user

        return (
            user.is_authenticated
            and user.groups.filter(name='Support').exists()
        )


# =========================
# Support Dashboard
# =========================

class SupportDashboardView(
    LoginRequiredMixin,
    SupportRequiredMixin,
    TemplateView
):
    template_name = 'support-dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        tickets = Ticket.objects.all()

        context['total_tickets'] = tickets.count()
        context['open_tickets'] = tickets.filter(status='open').count()

        context['in_progress_tickets'] = tickets.filter(
            status='in_progress'
        ).count()

        context['resolved_tickets'] = tickets.filter(
            status='resolved'
        ).count()

        context['closed_tickets'] = tickets.filter(
            status='closed'
        ).count()

        context['recent_tickets'] = tickets.order_by(
            '-created_at'
        )[:5]

        return context


# =========================
# Support Ticket List
# =========================

class SupportTicketListView(
    LoginRequiredMixin,
    SupportRequiredMixin,
    ListView
):
    model = Ticket
    template_name = 'support-ticket-list.html'
    context_object_name = 'tickets'

    def get_queryset(self):
        queryset = Ticket.objects.all().order_by('-created_at')

        search = self.request.GET.get('search')
        status = self.request.GET.get('status')
        priority = self.request.GET.get('priority')
        category = self.request.GET.get('category')

        if search:
            queryset = queryset.filter(title__icontains=search)

        if status:
            queryset = queryset.filter(status=status)

        if priority:
            queryset = queryset.filter(priority=priority)

        if category:
            queryset = queryset.filter(category_id=category)

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['categories'] = Category.objects.all()

        context['search'] = self.request.GET.get('search', '')
        context['selected_status'] = self.request.GET.get('status', '')
        context['selected_priority'] = self.request.GET.get('priority', '')
        context['selected_category'] = self.request.GET.get('category', '')

        return context


# =========================
# Support Ticket Detail
# =========================

class SupportTicketDetailView(
    LoginRequiredMixin,
    SupportRequiredMixin,
    DetailView
):
    model = Ticket
    template_name = 'support-ticket-detail.html'
    context_object_name = 'ticket'

    def get_queryset(self):
        return Ticket.objects.all()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['reply_form'] = ReplyForm()

        context['status_form'] = TicketStatusForm(
            instance=self.object
        )
        context['assigned_form'] = TicketAssignmentForm(instance=self.object)

        return context

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()

        action = request.POST.get('action')

        # Change Ticket Status
        if action == 'change_status':

            form = TicketStatusForm(
                request.POST,
                instance=self.object
            )

            if form.is_valid():
                form.save()

                return redirect(
                    'tickets:support-ticket-detail',
                    pk=self.object.pk
                )

            context = self.get_context_data()
            context['status_form'] = form

            return self.render_to_response(context)

        # Send Reply
        elif action == 'reply':

            form = ReplyForm(request.POST)

            if form.is_valid():
                reply = form.save(commit=False)

                reply.ticket = self.object
                reply.user = request.user

                reply.save()

                return redirect(
                    'tickets:support-ticket-detail',
                    pk=self.object.pk
                )

            context = self.get_context_data()
            context['reply_form'] = form

            return self.render_to_response(context)
        
        # assign_ticket
        if action =='assign_ticket':
            form = TicketAssignmentForm(request.POST,instance=self.object)
            if form.is_valid():
                form.save()
                return redirect('tickets:support-ticket-detail',pk=self.object.pk)
            context = self.get_context_data()
            context['assignment_form'] = form()
            return self.render_to_response(context)
        
        # Unknown Action
        return redirect(
            'tickets:support-ticket-detail',
            pk=self.object.pk
        )
