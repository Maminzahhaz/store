from django.db import models



class Category(models.Model):
    title = models.CharField(max_length = 150)
    created_at = models.DateTimeField(auto_now = True)
    updated_at = models.DateTimeField(auto_now = True)

    def __str__(self):
        return f" {self.title} "

    class Meta:
        verbose_name_plural = "categories"


class Product(models.Model):
    categories = models.ManyToManyField(Category,related_name = "categories")
    title = models.CharField(max_length = 150)
    description = models.TextField()
    number_of_products = models.PositiveIntegerField()
    color = models.CharField(max_length = 60)
    price = models.FloatField()
    image = models.ImageField(upload_to = "products/")


    def __str__(self):
        return f"{self.name} : {self.description[:50]}"