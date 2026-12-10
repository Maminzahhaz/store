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

    Company_name = models.CharField(max_length = 150)
    adverting_text = models.TextField()
    helps = models.ForeignKey(Help, related_name = "helps", on_delete = models.DO_NOTHING)
    shops = models.ForeignKey(Shop, related_name = "shops", on_delete = models.DO_NOTHING)
    socialmedias = models.ForeignKey(SocialMedia, related_name = "socialmedias", on_delete = models.DO_NOTHING)
    
    def __str__(self):
        return f" {self.Company_name} : {self.adverting_text[:60]}"
