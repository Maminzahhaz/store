from django.shortcuts import render
from django.views import View
from django.views.generic.edit import FormView
from .froms import LoginForm, RegisterForm

class LoginView(FormView):

    template_name = "accounts/login.html"
    form_class = LoginForm
    success_url = "/information posted right./"


class RegisterView(FormView):

    template_name = "accounts/register.html"
    form_class = RegisterForm
    success_url = "/information posted right./"


class ProfileView(View):
    
    def get(self, request):
        return render(request, "accounts/profile.html", {})