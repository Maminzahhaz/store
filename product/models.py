from django.db import models
from django.utils import timezone


class Category(models.Model):
    title = models.CharField(max_length = 150)
    image = models.ImageField(upload_to = "category/", default = "default/default_image_for_categories.png")
    number_of_product = models.PositiveIntegerField(default = 0)
    created_at = models.DateTimeField(auto_now = True)
    updated_at = models.DateTimeField(auto_now = True)

    def __str__(self):
        return f" {self.title} "

    class Meta:
        verbose_name_plural = "categories"


class Product(models.Model):
    categories = models.ManyToManyField(Category,related_name = "categories")
    title = models.CharField(max_length = 150)
    slug = models.SlugField(unique=True)
    description = models.TextField()
    number_of_products = models.PositiveIntegerField()
    color = models.CharField(max_length = 60)
    price = models.FloatField()
    image = models.ImageField(upload_to = "products/", default = "default/default_image_for_product.png")
    favorite = models.BooleanField(default = False, blank = True)
    weeks_best_seller = models.BooleanField(default = False)

    def __str__(self):
        return f"{self.title} : {self.description[:50]}"

    def get_absolute_url(self):
        return f"product/{self.slug}/"



class DailyDeal(models.Model):
    product = models.ForeignKey(Product, on_delete = models.CASCADE, related_name = "product")
    og_price = models.IntegerField()
    discount = models.IntegerField()
    discounted_price = models.IntegerField(null = True)
    sell_price = models.IntegerField(null = True)
    start_date = models.DateField(default = timezone.now)
    end_date = models.DateField(default = timezone.now)
    is_active = models.BooleanField(default = False)

    @property
    def discounted_price(self):
        return ((self.og_price)*(self.discount))/100

    @property
    def sell_price(self):
        return ((self.og_price)-(self.discounted_price))

    @property
    def is_active(self):
        now = timezone.now()
        return (self.start_date <= now) and (now <= self.end_date)

    def __str__(self):
        return(f"{self.product.title}/ discount:{self.discount}/sell price:{self.sell_price}")