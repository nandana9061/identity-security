from django.db import models


class user_detailsss(models.Model):
    userphoto=models.ImageField()
    username=models.CharField(max_length=200)
    useremail=models.CharField(max_length=200)
    userphone=models.CharField(max_length=200)
    userpassword=models.CharField(max_length=200)


# Create your models here.
