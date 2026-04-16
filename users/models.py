from django.db import models
from django.contrib.auth.models import  AbstractUser
from shared.models import  BaseModel
# Create your views here.

class CustomUser(BaseModel, AbstractUser):
    photo = models.ImageField(upload_to='users/', default='users/default_photo.png', blank=True, null=True)
    phone_number = models.CharField(max_length=12, unique=True, blank=True, null=True)

    def __str__(self):
        return self.username



