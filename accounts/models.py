from django.db import models
from django.contrib.auth.models import AbstractUser
from product.models import Product
# rewriting model user for login by phone number
from shop import settings


class User(AbstractUser):
    phone_number = models.CharField(
        max_length=11,
        unique=True,
        null=True,
        blank=True
    )

    user_image = models.ImageField(upload_to = "users", blank=True, null=True, default = "")
    

class Comment(models.Model):

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete = models.CASCADE, related_name = "comments")
    product = models.ForeignKey(Product, on_delete = models.CASCADE, related_name = "comments")
    body = models.TextField()
    rating = models.PositiveIntegerField()
    created_at = models.DateTimeField(auto_now_add = True)
    verified_buyer = models.BooleanField(default = False)

    def __str__(self):
        return f"{self.user.username} commented about {self.product.title}: {self.body[:35]}"

class CartItem(models.Model):

    user = models.ForeignKey(User, on_delete = models.CASCADE, related_name = "cartitems")
    product = models.ForeignKey(Product, on_delete = models.CASCADE, related_name = "cartitems")
    quantity = models.PositiveIntegerField(default = 1)
    created_at = models.DateTimeField(auto_now_add = True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['user', 'product'],
                name='unique_user_product_cart'
            )
        ]

    def __str__(self):
        return f'{self.user} - {self.product}'
        