from django.urls import path
from .views import logout_view, registration,loggin
app_name = 'accounts'
urlpatterns = [
    path("sign-up/",registration,name='sign-up'),
    path('login/',loggin,name='login'),
    path('logout/',logout_view,name='logout'),
]