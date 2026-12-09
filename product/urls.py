from . import views
from django.urls import path

urlpatterns = [
    path("product", views.Product.as_view(), name = "product")
]