from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import RegexValidator

# Create your models here.

phone_regex = RegexValidator(regex=r'^\+?1?\d{9,15}$', message="Phone number must be 9-15 digits with optional +")  

USER_ROLES = (
    ('admin', 'Administrator'),       # System administrator - full access
    ('teacher', 'Teacher'),   # Teaching staff can manage own courses, student info
    ('student', 'Student'),   # Student can view grades, attendance, communicate
    ('parent', 'Parent'),     # Parents/Guardians - can view their children's data
    ('staff', 'Staff'),       # Handle admin tasks & communication
    ('accountant', 'Accountant'), # Finance staff - manage fees, payments
    ('librarian', 'Librarian'),   # Library staff - manage books, issues
)

class User(AbstractUser):
    '''
    Custom User model that extends Django's AbstractUser.
    
    This model adds extra fields needed for school management:
    - role: What type of user (student, teacher, etc.)
    - phone_number: Contact number with validation
    - address: Physical address
    - date_of_birth: Birth date
    - profile_picture: User avatar image
    - is_verified: Email/account verification status
    - created_at: When the account was created
    - updated_at: When the account was last modified
    
    Inherits from AbstractUser which provides:
    - username, password, email
    - first_name, last_name
    - date_joined, last_login
    - is_active, is_staff, is_superuser
    - groups, user_permissions
    '''
    role = models.CharField(max_length=20, choices=USER_ROLES, default='student')
    phone_number = models.CharField(validators=[phone_regex], max_length=17, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    date_of_birth = models.DateField(blank=True, null=True)
    profile_picture = models.ImageField(upload_to='profile_pics/', blank=True, null=True)
    is_verified = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    
    # ======== META CLASS ========
    class Meta:
        verbose_name = 'User'
        verbose_name_plural = 'Users'
        ordering = ['-created_at']
        
    # ======== STRING REPRESENTATION ========
    def __str__(self):
        return f"{self.username} ({self.get_role_display()})"   
    
    
    # ======== Property Methods for Role Checks ========
    
    @property
    def is_administrator(self):
        '''Return True if the user is an administrator, otherwise False.'''
        return self.role == 'admin'
        
    @property
    def is_teacher(self):
        '''Return True if the user is a teacher, otherwise False.'''
        return self.role == 'teacher'
    
    @property
    def is_student(self):
        '''Return True if the user is a student, otherwise False.'''
        return self.role == 'student'
    
    @property
    def is_parent(self):
        '''Return True if the user is a parent, otherwise False.'''
        return self.role == 'parent'
    
    @property
    def is_staff_role(self):
        '''Return True if the user is a staff member, otherwise False.'''
        return self.role == 'staff'
    
    @property
    def is_accountant(self):
        '''Return True if the user is an accountant, otherwise False.'''
        return self.role == 'accountant'
    
    @property
    def is_librarian(self):
        '''Return True if the user is a librarian, otherwise False.'''
        return self.role == 'librarian'
    
    @property
    def is_non_teaching_staff(self):
        '''Return True if the user is any type of non-teaching staff (staff, accountant, librarian), otherwise False.'''
        return self.role in ['staff', 'accountant', 'librarian']