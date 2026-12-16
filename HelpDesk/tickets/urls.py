from django.urls import path
from .views import home ,DashboardView,CreateTicket,ListTicketView,DetailTicketView,UpdateTicketView,DeleteTicket,SupportDashboardView,SupportDashboardView,SupportTicketListView,SupportTicketDetailView

app_name = 'tickets'
urlpatterns = [
    
    path("",home ,name='home'),
    
    path("dashboard/",DashboardView.as_view(),name='dashboard'),
    
    path("create-ticket/",CreateTicket.as_view(),name='create-ticket'),
    
    path("list-ticket/",ListTicketView.as_view(),name='list-ticket'),
    
    path("detail-ticket/<int:pk>/",DetailTicketView.as_view(),name='detail-ticket'),
    
    path("update-ticket/<int:pk>/",UpdateTicketView.as_view(),name='update-ticket'),
    
    path("delete-ticket/<int:pk>/",DeleteTicket.as_view(),name='delete-ticket'),
    
    # support urls
    
    path("support-dashboard/",SupportDashboardView.as_view(),name='support'),
    path('support-dashboard-ticket-list/',SupportTicketListView.as_view(),name='support-ticket-list'),
    path("support-dashboard-ticket-detail/<int:pk>/",SupportTicketDetailView.as_view(),name='support-ticket-detail'),
    

    


]
