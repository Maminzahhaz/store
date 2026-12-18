from django.db import models

class Company(models.Model):
    title = models.CharField(max_length = 150)
    
    class Meta:
        verbose_name_plural = "companies"
        
    def __str__(self):
        return f" {self.title}"

class Help(models.Model):
    
    title = models.CharField(max_length = 150)
    description = models.TextField()

    def __str__(self):
        return f" {self.title} : {self.description[:60]}"

class Shop(models.Model):
    title = models.CharField(max_length = 150)
    
    def __str__(self):
        return f"{self.title}"

class SocialMedia(models.Model):
    title = models.CharField(max_length = 150)
    image = models.ImageField(upload_to = "socialmedia/")

    def __str__(self):
        return f" {self.title}"

class Footer(models.Model):
    title = models.CharField(max_length = 150, default = "main", unique = True)
    companies = models.ManyToManyField(Company, related_name= "companies")
    adverting_text = models.TextField()
    helps = models.ManyToManyField(Help, related_name = "helps")
    shops = models.ManyToManyField(Shop, related_name = "shops")
    socialmedias = models.ManyToManyField(SocialMedia, related_name = "socialmedias")
    
    def __str__(self):
        return f" {self.title} : {self.adverting_text[:30]}"
