from django.http import HttpResponse
from django.shortcuts import get_object_or_404, render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth import get_user_model
from django.shortcuts import render
from django.core.mail import send_mail
from django.conf import settings
from django.views import View
from requests import request
from .models import Profile
import pyotp
from django.core.mail import send_mail
from django.conf import settings
from django.contrib import messages
from django.shortcuts import redirect, render
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator



User = get_user_model()


# def home(request):
#     return render(request, "home.html")

class HomeView(View):
    def get(self, request):
        return render(request, "home.html")

class LoginPageView(View):
    def get(self, request):
        return render(request, 'login.html')
    def post(self, request):
        if request.method == "POST":
            username = request.POST.get("username")
            password = request.POST.get("password")

        if not username or not password:
            messages.error(request, "Both username and password are required")
            return redirect("/login/")

        user = authenticate(request, username=username, password=password)

        if user is None:
            messages.error(request, "Invalid username or password")
            return redirect("/login/")
        else:
            login(request, user)
            return redirect("/home/")


# def login_page(request):
    # if request.method == "POST":
    #         username = request.POST.get("username")
    #         password = request.POST.get("password")

    # if not username or not password:
    #     messages.error(request, "Both username and password are required")
    #     return redirect("/login/")

    # user = authenticate(request, username=username, password=password)

    # if user is None:
    #     messages.error(request, "Invalid username or password")
    #     return redirect("/login/")
    # else:
    #     login(request, user)
    #     return redirect("/home/")
    

    # return render(request, "login.html")


# def signup_page(request):
#     if request.method == "POST":
#         firstname = request.POST.get("firstname")
#         lastname = request.POST.get("lastname")
#         email = request.POST.get("username")
#         password = request.POST.get("password")

#         otp = random.randint(100000, 999999)

#         request.session["signup_data"]={
#             "firstname": firstname,
#             "lastname": lastname,
#             "email": email,
#             "password": password,
#             "otp": str(otp)
#         }

#         subject = "Your OTP Verification Code"
#         message = f"Hi {firstname},\n\nYour OTP is {otp}. It is valid for 10 minutes."
#         from_email = settings.EMAIL_HOST_USER
#         send_mail(subject, message, from_email, [email])

#         messages.info(request, "OTP sent to your email. Please verify.")
#         return redirect("verify_otp")

#     return render(request, "signup.html")

class SignupView(View):
    def get(self, request):
        return render(request, "signup.html")
    def post(self, request):
        if request.method == "POST":
            firstname = request.POST.get("firstname")
            lastname = request.POST.get("lastname")
            email = request.POST.get("username")
            password = request.POST.get("password")

            secret = pyotp.random_base32() 

            totp = pyotp.TOTP(secret)

            otp = totp.now()

            request.session["signup_data"] = {
                "firstname": firstname,
                "lastname": lastname,
                "email": email,
                "password": password,
                "secret": secret  
            }

            subject = "Your OTP Verification Code"
            message = f"Hi {firstname},\n\nYour OTP is {otp}. It is valid for 30 seconds."
            from_email = settings.EMAIL_HOST_USER
            send_mail(subject, message, from_email, [email])

            messages.info(request, "OTP sent to your email. Please verify.")
        return redirect("verify_otp")

# def signup_page(request):
#     if request.method == "POST":
#         firstname = request.POST.get("firstname")
#         lastname = request.POST.get("lastname")
#         email = request.POST.get("username")
#         password = request.POST.get("password")

#         secret = pyotp.random_base32() 

#         totp = pyotp.TOTP(secret)

#         otp = totp.now()

#         request.session["signup_data"] = {
#             "firstname": firstname,
#             "lastname": lastname,
#             "email": email,
#             "password": password,
#             "secret": secret  
#         }

#         subject = "Your OTP Verification Code"
#         message = f"Hi {firstname},\n\nYour OTP is {otp}. It is valid for 30 seconds."
#         from_email = settings.EMAIL_HOST_USER
#         send_mail(subject, message, from_email, [email])

#         messages.info(request, "OTP sent to your email. Please verify.")
#         return redirect("verify_otp")

#     return render(request, "signup.html")

class VerifyOtpView(View):
    def get(self, request):
        return render(request, "verify_otp.html")
    def post(self, request):
        if request.method == "POST":
            entered_otp = request.POST.get("otp")
            signup_data = request.session.get("signup_data")

            if not signup_data:
                messages.error(request, "Session expired. Please sign up again.")
                return redirect("signup_page")

            secret = signup_data["secret"]
            totp = pyotp.TOTP(secret)

            if totp.verify(entered_otp, valid_window=2):  
                user = User.objects.create_user(
                    username=signup_data["email"],
                    first_name=signup_data["firstname"],
                    last_name=signup_data["lastname"],
                    email=signup_data["email"],
                    password=signup_data["password"]
                )
                user.save()

                del request.session["signup_data"]

                messages.success(request, "Signup successful! You can now login.")
                return redirect("login")
            else:
                messages.error(request, "Invalid or expired OTP. Please try again.")
                return redirect("verify_otp")


# def verify_otp(request):
#     if request.method == "POST":
#         entered_otp = request.POST.get("otp")
#         signup_data = request.session.get("signup_data")

#         if not signup_data:
#             messages.error(request, "Session expired. Please sign up again.")
#             return redirect("signup_page")

#         secret = signup_data["secret"]
#         totp = pyotp.TOTP(secret)

#         if totp.verify(entered_otp, valid_window=2):  
#             user = User.objects.create_user(
#                 username=signup_data["email"],
#                 first_name=signup_data["firstname"],
#                 last_name=signup_data["lastname"],
#                 email=signup_data["email"],
#                 password=signup_data["password"]
#             )
#             user.save()

#             del request.session["signup_data"]

#             messages.success(request, "Signup successful! You can now login.")
#             return redirect("login_page")
#         else:
#             messages.error(request, "Invalid or expired OTP. Please try again.")
#             return redirect("verify_otp")

#     return render(request, "verify_otp.html")

 
class LogoutView(View):
    def get(self, request):
        logout(request)
        messages.success(request, "You have been logged out successfully!")
        return redirect("login")

# def logout_view(request):
#     logout(request)
#     messages.success(request, "You have been logged out successfully!")
#     return redirect('login_page')


@method_decorator(login_required, name='dispatch')
class EditDetailsView(View):
    def get(self, request):
        return render(request, "edit_details.html")

    def post(self, request):
        dob = request.POST.get("dob")
        adhar = request.POST.get("adhar")

        profile, created = Profile.objects.get_or_create(user=request.user)

        if "image" in request.FILES:
            profile.image = request.FILES["image"]

        profile.dob = dob
        profile.adhar = adhar
        profile.save()

        return redirect("my_profile")


# @login_required
# def edit_details(request):
#     if request.method == 'POST':
#         dob = request.POST.get('dob')
#         adhar = request.POST.get('adhar')
#         profile, created = Profile.objects.get_or_create(user=request.user)
#         if('image' in request.FILES):
#             profile.image = request.FILES['image']
#         profile.dob = dob
#         profile.adhar = adhar
#         profile.save()

#         return redirect('my_profile')
    
#     return render(request, 'edit_details.html')


class MyProfileView(View):
    login_url = 'login'
    redirect_field_name = None

    def get(self, request):
        profile, created = Profile.objects.get_or_create(user=request.user)
        return render(request, 'view_details.html',{'profile':profile})
        
# def my_profile(request):
#     profile, created = Profile.objects.get_or_create(user=request.user)
#     return render(request, 'view_details.html',{'profile':profile})


class ShowUserInfo(View):
    def get(self, request):
        dob = request.session.get('dob')
        adhar = request.session.get('adhar')  
        return render(request, 'edited_info.html', {'dob': dob, 'adhar': adhar})
        
    
# def show_user_info(request): 
#     dob = request.session.get('dob')
#     adhar = request.session.get('adhar')  
#     return render(request, 'edited_info.html', {'dob': dob, 'adhar': adhar})