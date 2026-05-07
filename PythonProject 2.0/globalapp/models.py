from django.db import models

# create your models here.
class Student(models.Model):
    name = models.CharField(max_length=20)
    phone= models.CharField(max_length=10)
    email=models.EmailField()
class Product(models.Model):
    name = models.CharField(max_length=20)
    price = models.CharField(max_length=20)
class College(models.Model):
    name=models.CharField(max_length=20)
    course = models.CharField(max_length=20)
    fees = models.CharField(max_length=20)


