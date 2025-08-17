from django.db import models

# Create your models here.

class Category(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField(max_length=1000)

    def __str__(self):
        return self.name

class Item(models.Model):
    category = models.ForeignKey(Category, on_delete= models.CASCADE)
    name = models.CharField(max_length=200)
    description = models.TextField(max_length=1000)
    add_date = models.DateTimeField(auto_now_add=True)
    update_date = models.DateTimeField(auto_now= True)
