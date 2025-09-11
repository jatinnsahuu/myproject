from django.contrib import admin
from .models import CustomUser, Profile, MoreDetails
from django.contrib import admin


@admin.register(CustomUser)
class CustomUserAdmin(admin.ModelAdmin):
    list_display = ("email", "first_name", "last_name")

@admin.register(MoreDetails)
class MoreDetailsAdmin(admin.ModelAdmin):
    list_display = ("user", "dob", "adhar") 

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'requests_count')
    search_fields = ('user__username',)
