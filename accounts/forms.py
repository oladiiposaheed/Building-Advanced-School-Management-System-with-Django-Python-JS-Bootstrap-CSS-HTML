from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User

# FORM 1: CREATE USER REGISTRATION FORM (ModelForm)
class UserRegistrationForm(UserCreationForm):
    '''
    Form for creating new user accounts.
    Extends UserCreationForm which provides password1 and password2 fields.
    '''
    
    date_of_birth = forms.DateField(
        required=False,
        widget=forms.DateInput(attrs={'type': 'date'}),
        help_text='Select your date of birth (optional)'
    )
    
    # Connect the form to our User model and specify which fields to include.
    class Meta:
        
        # Connect this form to the User model
        model = User
        
        # List of fields to include in the form
        fields = ['username', 'first_name', 'last_name', 'email', 'role', 'date_of_birth', 'password1', 'password2']
    
        # Widgets customize how fields appear in HTML
        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Choose a username'
            }),
            
            'first_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your first namee'
            }),
            
            'last_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your last namee'
            }),
            
            'email': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'your.email@xyz.com'
            }),
            
            'tole': forms.TextInput(attrs={
                'class': 'form-control', # Dropdown select styling
            }),
        }
        
        # Custom labels for fields (overrides default model labels)
        labels = {
            'username': 'Username',
            'first_name': 'First Name',
            'last_name': 'Last Name',
            'email': 'Email Address',
            'role': 'I am a'
        }
        
        # Help text appears below fields to guide users
        help_texts = {
            'username': 'Required. 50 characters or fewer. Letters, digits and @/./+/-/_ only.',
            'email': 'We will never share your email with anyone else.',
            'role': 'Select your role in the school management system.'
        }
        
        
        #Add a custom validation method to check if email already exists.
        def clean_email(self):
            '''
            Checks if email already exists in the database
            '''
            
            # Get the email from cleaned_data
            email = self.cleaned_data.get('email')
            
            # Check if email already exists (excluding current user - not needed for registration)
            if User.objects.filter(email=email).exists():
                # If email exists, raise a validation error
                raise forms.ValidationError('This email is already registered.')
            
            # Return the validated email
            return email
        
        