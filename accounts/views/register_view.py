'''
Handles user registration - displaying form and processing submissions.

This view handles:
- GET requests: Display empty registration form
- POST requests: Validate form data and create new user account

'''

from django.shortcuts import render, redirect
from django.contrib import messages
from ..forms import UserRegistrationForm

def register_view(request):
    '''
        Handle user registration.
    
        This function:
        1. Shows empty registration form (GET request)
        2. Processes submitted form data (POST request)
        3. Validates and creates new user
        4. Shows success/error messages
        
        Parameters:
            request: HttpRequest object containing user data and submitted form
        
        Returns:
            HttpResponse: Registration page or redirect to login
    '''
    
    #Step1: Check if user is already logged in
    if request.user.is_authenticated:
        messages.info(request, 'You are already registered and logged in.')
        
        # Send user to a diffrerent url(dashboard url)
        return redirect('dashboard:index')
    
    #Step2: Handle form submission (POST request)

    # 'POST' means user submitted the form (clicked "Register" button)
    if request.method == 'POST':
        
        # STEP 3: Create form with submitted data
        form = UserRegistrationForm(request.POST)
        
        # STEP 4: Validate the form
        if form.is_valid():
            
            #Step 5: Save user to database
            user = form.save()
            
            #STEP 6: Show success message
            messages.success(request, f'Account for {user.username}! Please login.')
            
            #Step 7: Redirect to login page
            return redirect('accounts:login')
        
        else:
            # Step 8: Form has error
            messages.error(request, 'Please correct the errors below.')
            
    else:
        # Step 9: GET request - show empty form
        form = UserRegistrationForm()
        
    #Step 10: Prepare template data
    dict = {
        'form': form,
        'title': 'Register'
    }
    
    #Step 11: Render template
    return render(request, 'accounts/register.html', context=dict)