from django.urls import path
from .views import home ,DashboardView,CreateTicket
app_name = 'tickets'
urlpatterns = [
    path("",home ,name='home'),
    path("dashboard/",DashboardView.as_view(),name='dashboard'),
    path("create-ticket/",CreateTicket.as_view(),name='create-ticket'),
    


]
