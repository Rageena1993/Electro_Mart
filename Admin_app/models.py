from django.db import models

# Create your models here.
class CategoryDb(models.Model):
    Category_name = models.CharField(max_length=100, null=True, blank=True)
    Description = models.CharField(max_length=100, null=True, blank=True)
    Category_Image = models.ImageField(upload_to="Category Images", null=True, blank=True)




class ProductDb(models.Model):
    CategoryName = models.CharField(max_length=100, null=True, blank=True)
    Product_Name = models.CharField(max_length=100, null=True, blank=True)
    Price = models.IntegerField(null=True, blank=True)
    Short_Description = models.TextField(null=True, blank=True)
    Detailed_Description = models.TextField(null=True, blank=True)
    Brand = models.CharField(max_length=100, null=True, blank=True)
    Image1= models.ImageField(upload_to="Product Images", null=True, blank=True)
    Image2 = models.ImageField(upload_to="Product Images", null=True, blank=True)
    Image3 = models.ImageField(upload_to="Product Images", null=True, blank=True)