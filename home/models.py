from django.db import models

# Create your models here.
class User(models.Model):
    name=models.CharField(max_length=20)
    age=models.IntegerField()
    ph_no=models.IntegerField()
    city=models.CharField()
    