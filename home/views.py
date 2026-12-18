from django.shortcuts import render
from django.views import View
from product.models import Product, Category, DailyDeal
from accounts.models import Comment
class Home(View):
    products = Product.objects.all()
    categories = Category.objects.all()
    dailydeals = DailyDeal.objects.all()
    comments = Comment.objects.all()
    context = {"products" : products,
               "categories" : categories,
               "dailydeals" : dailydeals,
               "comments" : comments}

    def get(self,request):
        return render(request, "home/home.html", self.context)


