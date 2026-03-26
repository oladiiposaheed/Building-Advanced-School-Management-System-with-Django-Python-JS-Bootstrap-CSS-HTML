from django.shortcuts import render
from django.contrib import messages

def login_view(request):
    
    dict = {
        'title': 'Login',
        'message': 'Login page coming soon!'
    }
    
    return render(request, 'accounts/login.html', context=dict)