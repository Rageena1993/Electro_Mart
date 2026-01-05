from django.db import models

# Create your models here.
class User_registerationDb(models.Model):
    User_name = models.CharField(max_length=100, null=True, blank=True)
    Password = models.CharField(max_length=100, null=True, blank=True)
    Confirm_Password = models.CharField(max_length=100, null=True, blank=True)
    Email = models.EmailField(max_length=100,null=True, blank=True)


class ContactDb(models.Model):
    Your_name = models.CharField(max_length=100, null=True, blank=True)
    Your_email = models.EmailField(max_length=100, null=True, blank=True)
    Your_phone = models.IntegerField(null=True, blank=True)
    Message = models.CharField(max_length=100, null=True, blank=True)
    Subject = models.CharField(max_length=100, null=True, blank=True)
