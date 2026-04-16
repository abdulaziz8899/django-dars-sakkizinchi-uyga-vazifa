from django.db import models
from users.models import CustomUser
from shared.models import BaseModel
from django.core.validators import MaxValueValidator, MinValueValidator


class Category(BaseModel):
    title = models.CharField(max_length=120)

    def __str__(self):
        return self.title


class Products(BaseModel):
    title = models.CharField(max_length=120)
    desc = models.TextField()
    price = models.DecimalField(max_digits=7, decimal_places=2)
    discount = models.PositiveIntegerField(blank=True, null=True)
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='products')
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products')

    def __str__(self):
        return self.title


class ProductImages(BaseModel):
    photo = models.ImageField(upload_to='products/', default='products/default_image.png', blank=True, null=True)
    product = models.ForeignKey(Products, on_delete=models.CASCADE, related_name='images')

    def __str__(self):
        return self.product.title


class Comment(BaseModel):
    product = models.ForeignKey(Products, on_delete=models.CASCADE, related_name='comments')
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='comments')
    text = models.CharField(max_length=120, blank=True, null=True)
    rate = models.PositiveIntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])

    def __str__(self):
        return f"{self.user.username}|||{self.product.title}"


class Saved(BaseModel):
    product = models.ForeignKey(Products, on_delete=models.CASCADE, related_name='likes')
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='likes')














