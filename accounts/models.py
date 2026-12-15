from django.db import models
from django.contrib.auth.models import AbstractUser

# rewriting model user for login by phone number

class User(AbstractUser):
    phone_number = models.CharField(
        max_length=11,
        unique=True,
        null=True,
        blank=True
    )

    user_image = models.ImageField(upload_to = "users", blank=True, null=True)