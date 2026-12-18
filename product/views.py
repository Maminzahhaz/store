from django.shortcuts import render
from django.views import View
from django.views.generic.list import ListView
from django.utils import timezone
from .models import Product, Category

class ProductView(View):

    def get(self,request,slug):
        categories = Category.objects.all() 
        product = Product.objects.get(slug = slug)
        context = {"product" : product, "categories" : categories}
        return render(request, "product/product.html", context)



class ProductListView(ListView):
    model = Product
    template_name = "product/products_list.html"
    context_object_name = "products"
    paginate_by = 40









# class ProductList(ListView):
#     model = Product
#     pageinate_by = 10

#     def get_context_data(self, **kwargs):
#         context = super().get_context_data(**kwargs)
#         context["now"] = timezone.now()
#         return context