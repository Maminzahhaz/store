from . import views
from django.urls import path


app_name = "products"

urlpatterns = [
    path("product/<slug:slug>/", views.ProductView.as_view(), name = "product"),
    path("productslist", views.ProductListView.as_view(), name = "productlist"),
]