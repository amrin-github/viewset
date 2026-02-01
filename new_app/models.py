from django.db import models

# Create your models here.
class Student(models.Model):
    name = models.CharField(max_length=20)
    age = models.IntegerField()
    phone_number = models.CharField(max_length=10)
    image = models.ImageField(upload_to='product/')