from django.shortcuts import render
from django.views import View
from django.views.generic.edit import FormView
from .froms import LoginForm, RegisterForm, ProfileForm
from django.contrib.auth import authenticate, login, logout
from django.urls import reverse_lazy
from .models import User
from django.shortcuts import redirect


class LoginView(FormView):

    def dispatch(self, request, *args, **kwargs):

        if request.user.is_authenticated:
            return redirect("home:home")

        return super().dispatch(request, *args, **kwargs)

    template_name = "accounts/login.html"
    form_class = LoginForm
    success_url = reverse_lazy("home:home")

    def form_valid(self, form):
        username = form.cleaned_data.get("username")
        password = form.cleaned_data.get("password")

        user = authenticate(self.request, username = username, password = password)
        
        if user is not None:
            login(self.request, user)
            return super().form_valid(form)

        form.add_error(None, "the username or password is incorrect")
        return self.form_invalid(form)    
        

class RegisterView(FormView):

    def dispatch(self, request, *args, **kwargs):

        if request.user.is_authenticated:
            return redirect("home:home")

        return super().dispatch(request, *args, **kwargs)

    template_name = "accounts/register.html"
    form_class = RegisterForm
    success_url = reverse_lazy("home:home")

    def form_valid(self, form):
        username = form.cleaned_data.get("username")
        email = form.cleaned_data.get("email")
        password = form.cleaned_data.get("password")
        
        user = User.objects.create(username = username, password = password, email = email)

        login(self.request, user)
        return super().form_valid(form)


class logoutView(View):

    def get(self, request):
        logout(request)
        return redirect("home:home")

class ProfileView(View):
    def get(self, request):
        form = ProfileForm()
        return render(request, "accounts/profile.html", {"profile_form" : form})