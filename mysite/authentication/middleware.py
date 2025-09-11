import datetime

from django.conf import settings
from django.contrib.auth import logout
from django.shortcuts import redirect
from django.utils.deprecation import MiddlewareMixin
from django.utils.deprecation import MiddlewareMixin
from authentication.models import Profile


class AutoLogoutMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.user.is_authenticated:
            now = datetime.datetime.now()
            last_activity = request.session.get("last_activity")

            print(f"Now: {now}") 
            print(f"Last activity: {last_activity}")

            if last_activity:
                last = datetime.datetime.strptime(last_activity, "%Y-%m-%d %H:%M:%S")
                diff = (now - last).total_seconds()
                if(diff) > getattr(settings, 'AUTO_LOGOUT_DELAY', 600):
                    logout(request)
                    request.session.flush()
                    return redirect('login')
            else:
                print("No last activity found, initializing now!")

            request.session['last_activity'] = now.strftime("%Y-%m-%d %H:%M:%S")

        return self.get_response(request)
    

class RequestCountMiddleware(MiddlewareMixin):
    def process_view(self, request, view_func, view_args, view_kwargs):
        if request.user.is_authenticated:
            profile, created = Profile.objects.get_or_create(user=request.user)
            profile.requests_count += 1
            profile.save(update_fields=["requests_count"])
        return None




