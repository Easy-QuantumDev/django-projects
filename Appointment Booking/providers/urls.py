from django.urls import path
from .views import ProviderCreateView,ProviderListView,ProviderDetailView,ProviderUpdateView,ProviderDeleteView
app_name = 'providers'
urlpatterns = [
    
    path("create/",ProviderCreateView.as_view(),name='create'),
    
    path("list/",ProviderListView.as_view(),name='list'),
    
    path("detail/",ProviderDetailView.as_view(),name='detail'),

    path("update/",ProviderUpdateView.as_view(),name='update'),
    
    path("delete/",ProviderDeleteView.as_view(),name='delete'),

]