from django.db import models

# Create your models here.

class Category(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField(max_length=1000)

    def __str__(self):
        return self.name

class Items(models.Model):
    category = models.ForeignKey(Category, on_delete= models.CASCADE)
    name = models.CharField(max_length=200, blank=False)
    image = models.CharField(max_length=10000, default="https://img.drz.lazcdn.com/static/np/p/d73312a2becafc50a24210348cc5dd76.jpg_720x720q80.jpg")
    description = models.TextField(max_length=1000)
    price = models.DecimalField(max_digits=6, decimal_places=2, default=0)
    add_date = models.DateTimeField(auto_now_add=True)
    update_date = models.DateTimeField(auto_now= True)

    def __str__(self):
        return self.name   




