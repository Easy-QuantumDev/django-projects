from django.urls import path
from .views import RegistrationFormView,LoginFormView,DashboardView
from django.contrib.auth.views import LogoutView
app_name = 'accounts'
urlpatterns = [
    # registration
    
    path('registration/',RegistrationFormView.as_view(),name='registration-view'),
    path("login/", LoginFormView.as_view(), name="login"),
    path('logout/',LogoutView.as_view(),name='logout'),
    
    # dashboard 
    path('dashboard/',DashboardView.as_view(),name='dashboard'),

]