from django.conf import settings
from django.contrib import admin
from django.urls import path, include
from authentication import views
from django.conf.urls.static import static
from authentication.views import LoginPageView, HomeView,LogoutView, SignupView, EditDetailsView, VerifyOtpView, MyProfileView, ShowUserInfo

urlpatterns = [
    path("", LoginPageView.as_view(), name="root"),   
    path("home/", HomeView.as_view(), name="home"),
    path("admin/", admin.site.urls),
    path("login/",LoginPageView.as_view(), name="login"),
    path("signup/", SignupView.as_view(), name="signup"),
    path("logout/", LogoutView.as_view(), name="logout"), 
    path('edit/', EditDetailsView.as_view(), name='edit_details'),
    path('verify-otp/', VerifyOtpView.as_view(), name='verify_otp'),
    path('view_details/', MyProfileView.as_view(), name='my_profile'),
    path('view_details/', ShowUserInfo.as_view() , name='view_details'),
    path('i18n/', include('django.conf.urls.i18n')),

]

if(settings.DEBUG):
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)