from django.db import models

# Create your models here.
class user_admin(models.Model):
    name = models.CharField(max_length=50)
    password = models.CharField(max_length=50)


class energetic_system_L1(models.Model):
    rollno = models.CharField(max_length=50)
    name = models.CharField(max_length=100)
    lastname = models.CharField(max_length=100)
    sex = models.CharField(max_length=1)
    birthday = models.CharField(max_length=10)
    email = models.EmailField()
    contact = models.CharField(max_length=10)
    address = models.CharField(max_length=50)

