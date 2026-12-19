from django.urls import path
from . import views

app_name = "accounts"

urlpatterns = [
    path("login/", views.LoginView.as_view(), name = "login"),
    path("logout/", views.logoutView.as_view(), name = "logout"),
    path("register/", views.RegisterView.as_view(), name = "register"),
    path("edit/", views.EditProfileView.as_view(),name="editprofile"),
    path("password/", views.ChangePasswordView.as_view(),name="changepassword"),
    path("cart/", views.CartView.as_view(), name = "cart"),
    
]