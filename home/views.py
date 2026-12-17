from django.shortcuts import render
from django.views import View
from product.models import Product, Category, DailyDeal

class Home(View):
    products = Product.objects.all()
    categories = Category.objects.all()
    dailydeals = DailyDeal.objects.all()
    context = {"products" : products, "categories" : categories, "dailydeals" : dailydeals}

    def get(self,request):
        return render(request, "home/home.html", self.context)


