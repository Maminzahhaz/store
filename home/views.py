from django.shortcuts import render
from django.views import View
from product.models import Product, Category

class Home(View):
    products = Product.objects.all()
    categories = Category.objects.all()
    context = {"products" : products, "categories" : categories}

    def get(self,request):
        return render(request, "home/home.html", self.context)


