from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class registerdb(models.Model):
    username=models.CharField(max_length=100,null=True,blank=True)
    userpassword=models.CharField(max_length=100,null=True,blank=True)
    userconfirmuserpassword=models.CharField(max_length=100,null=True,blank=True)
    usermobile=models.IntegerField(null=True,blank=True)
    useremail=models.EmailField(max_length=100,null=True,blank=True)


class contactdb(models.Model):
    contactname=models.CharField(max_length=100,null=True,blank=True)
    contactemail = models.CharField(max_length=100, null=True, blank=True)
    contactnumber=models.IntegerField(null=True,blank=True)
    contactsubject = models.CharField(max_length=100, null=True, blank=True)
    contactmessage=models.CharField(max_length=100,null=True,blank=True)
