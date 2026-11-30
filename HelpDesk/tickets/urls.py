from django.urls import path
from .views import home ,DashboardView,CreateTicket,ListTicketView,DetailTicketView
app_name = 'tickets'
urlpatterns = [
    path("",home ,name='home'),
    path("dashboard/",DashboardView.as_view(),name='dashboard'),
    path("create-ticket/",CreateTicket.as_view(),name='create-ticket'),
    path("list-ticket/",ListTicketView.as_view(),name='list-ticket'),
    path("detail-ticket/<int:pk>/",DetailTicketView.as_view(),name='detail-ticket'),
    
    


]
