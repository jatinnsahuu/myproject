from django.contrib import admin
from django.urls import path, include
from authentication import views

urlpatterns = [
    path("", views.login_page, name="root"),   
    path("home/", views.home, name="home"),
    path("admin/", admin.site.urls),
    path("login/", views.login_page, name="login_page"),
    path("signup/", views.signup_page, name="signup"),
    path("accounts/", include("django.contrib.auth.urls")),
    path("logout", views.logout_view, name="logout"), 
    path('edit/', views.edit_details, name='edit_details'),
    path('show_user_info/', views.show_user_info, name='show_user_info'),
    path('verify-otp/', views.verify_otp, name='verify_otp'),
]