from django import forms
from .models import User


class LoginForm(forms.Form):

    username = forms.CharField(max_length = 150,
    widget = forms.TextInput(attrs ={
        "class" : "form-control",
        "placeholder" : "Enter your username"
    }))

    password = forms.CharField(max_length = 150,
    widget = forms.PasswordInput(attrs = {
        "class" : "form-control",
        "placeholder" : "Enter your password"
    }))


class RegisterForm(forms.ModelForm):

    confrim_password = forms.CharField()

    class Meta:
        model = User
        fields = ["username", "email", "password"]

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
        
        self.fields['confrim_password'].widget.attrs.update({
        'class': 'form-control',
        'placeholder': 'Enter your password again'
        })


class ProfileForm(forms.ModelForm):

    class Meta:
        model = User
        fields = ["username", "first_name", "last_name", "email", "password", "user_image"]

    def init(self, *args, **kwargs):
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
        self.fields['user_image'].widget.attrs.update({
        'class': 'form-control',
        'placeholder': 'Enter your user image'
        })
        

class PasswordForm(forms.Form):
    current_password = forms.CharField(max_length = 150,
    widget = forms.PasswordInput(attrs = {
        "class" : "form-control",
        "placeholder" : "Enter your current password"
    }))
    
    new_password = forms.CharField(max_length = 150,
    widget = forms.PasswordInput(attrs = {
        "class" : "form-control",
        "placeholder" : "Enter your new password"
    }))

    confrim_new_password = forms.CharField(max_length = 150,
    widget = forms.PasswordInput(attrs = {
        "class" : "form-control",
        "placeholder" : "Enter your new password again"
    }))
    