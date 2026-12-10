from django import forms
from .models import User


class LoginForm(forms.ModelForm):
    
    class Meta:
        model = User
        fields = ["username", "email", "password", "phone_number"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['username'].widget.attrs.update({
        'class': 'form-control',
        'placeholder': 'Enter your username'
        })
        
        self.fields['email'].widget.attrs.update({
        'class': 'form-control',
        'placeholder': 'Enter your email'
        })
        
        self.fields['password'].widget.attrs.update({
        'class': 'form-control',
        'placeholder': 'Enter your password'
        })
        
        self.fields['phone_number'].widget.attrs.update({
        'class': 'form-control',
        'placeholder': 'Enter your phone number'
        })


class RegisterForm(forms.ModelForm):

    confrim_password = forms.CharField()

    class Meta:
        model = User
        fields = ["username","first_name", "last_name", "email", "password"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['username'].widget.attrs.update({
        'class': 'form-control',
        'placeholder': 'Enter your username'
        })

        self.fields['first_name'].widget.attrs.update({
        'class': 'form-control',
        'placeholder': 'Enter your firstname'
        })
        
        self.fields['last_name'].widget.attrs.update({
        'class': 'form-control',
        'placeholder': 'Enter your lastname'
        })
        
        self.fields['email'].widget.attrs.update({
        'class': 'form-control',
        'placeholder': 'Enter your email'
        })
        
        self.fields['password'].widget.attrs.update({
        'class': 'form-control',
        'placeholder': 'Enter your password'
        })
        
        self.fields['confrim_password'].widget.attrs.update({
        'class': 'form-control',
        'placeholder': 'Enter your password again'
        })