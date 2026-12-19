from django.shortcuts import render
from django.views import View
from django.views.generic.edit import FormView
from .froms import LoginForm, RegisterForm, ProfileForm, PasswordForm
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

    
    def dispatch(self, request, *args, **kwargs):

        if not request.user.is_authenticated:
            return redirect("home:home")

        return super().dispatch(request, *args, **kwargs)

    def get(self, request):
        logout(request)
        return redirect("home:home")


class EditProfileView(FormView):

    def dispatch(self, request, *args, **kwargs):

        if not request.user.is_authenticated:
            return redirect("home:home")

        return super().dispatch(request, *args, **kwargs)

    template_name = "accounts/profile/edit_profile.html"
    form_class = ProfileForm
    success_url = reverse_lazy("accounts:editprofile")

class ChangePasswordView(FormView):

    def dispatch(self, request, *args, **kwargs):

        if not request.user.is_authenticated:
            return redirect("home:home")
        return super().dispatch(request, *args, **kwargs)

    template_name = "accounts/profile/change_password.html"
    form_class = PasswordForm
    success_url = reverse_lazy("accounts:changepassword")

    # def form_valid(self,form):
    #     user = request.user
    #     current_password = form.cleaned_data.get("current_password")
    #     new_password = form.cleaned_date.get("new_password")
    #     confrim_new_password = form.cleaned_data.get("confrim_new_password")
    #     if current_password == user.password:
    #         if confrim_new_password == new_password:
    #             return redirect("accounts:change_password")

    #     form.add_error(None, "the current password is incorrect or new password and confrim new password doesn't mach")
    #     return self.form_invalid(form)


class CartView(View):
    
    def get(self, request):

        return render(request, "accounts/profile/cart.html")