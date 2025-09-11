from django.contrib import admin
from .models import CustomUser
from django.contrib import admin
from .models import CustomUser, MoreDetails


@admin.register(CustomUser)
class CustomUserAdmin(admin.ModelAdmin):
    list_display = ("email", "first_name", "last_name")  # adjust as needed

@admin.register(MoreDetails)
class MoreDetailsAdmin(admin.ModelAdmin):
    list_display = ("user", "dob", "adhar")  # adjust to your fields
