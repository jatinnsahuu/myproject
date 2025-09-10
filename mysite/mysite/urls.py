from django.conf import settings
from django.contrib import admin
from django.urls import path, include
from authentication import views
from django.conf.urls.static import static

urlpatterns = [
    path("", views.login_page, name="root"),   
    path("home/", views.home, name="home"),
    path("admin/", admin.site.urls),
    path("login/", views.login_page, name="login_page"),
    path("signup/", views.signup_page, name="signup"),
    path("accounts/", include("django.contrib.auth.urls")),
    path("logout/", views.logout_view, name="logout"), 
    path('edit/', views.edit_details, name='edit_details'),
    path('verify-otp/', views.verify_otp, name='verify_otp'),
    path('view_details/', views.my_profile, name='my_profile'),
    # path('view_details/', views.view_details, name='view_details'),


]

if(settings.DEBUG):
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)