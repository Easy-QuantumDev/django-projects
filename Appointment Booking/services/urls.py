from .views import ListServices,DetailService
from django.urls import path

app_name = 'services'

urlpatterns = [
    path('list/',ListServices.as_view(),name='services'),
    path('<int:pk>/',DetailService.as_view(),name='service-detail'),

]