from django.conf import settings
from django.http import HttpResponsePermanentRedirect

class RedirectMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if not request.is_secure() and settings.DEBUG is False:
            # Redirect to HTTPS URL
            url = request.build_absolute_uri(request.get_full_path())
            print(url)
            secure_url = url.replace('http://', 'https://')
            print(secure_url)
            return HttpResponsePermanentRedirect(secure_url)

        return self.get_response(request)