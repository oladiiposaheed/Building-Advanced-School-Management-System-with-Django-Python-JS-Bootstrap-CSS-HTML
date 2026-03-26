'''
    accounts/urls.py
    ================
    URL configuration for the accounts app.
    Maps URLs to their corresponding view functions.
'''

from django.urls import path
from . import views
#from accounts.views import register_view

app_name = 'accounts'

urlpatterns = [
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
]
