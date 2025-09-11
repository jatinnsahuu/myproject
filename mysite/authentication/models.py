from django.conf import settings
from django.db import models
from django.contrib.auth.models import AbstractUser
from django.contrib.auth.models import User

class CustomUser(AbstractUser):

    def __str__(self):
        return self.username


class Profile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    dob = models.DateField(null=True, blank=True)
    adhar = models.CharField(max_length=12, null=True, blank=True)
    image = models.ImageField(upload_to='profile_pics/', null=True, blank=True)
    requests_count = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.user.username
    

class MoreDetails(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)
    dob = models.DateField()
    adhar = models.CharField(max_length=12)
    image = models.ImageField(upload_to="profiles/", blank=True, null=True)

    def __str__(self):
        return f"{self.user.email} details"

        
