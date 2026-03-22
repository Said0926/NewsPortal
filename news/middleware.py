import pytz

from django.utils import timezone

class TimezoneMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        tzname = request.session.get('django_timezone')
        if tzname:
            timezone.activate(pytz.timezone(tzname))
        else:
            timezone.deactivate()
        return self.get_response(request)

# class UserAgentMiddleware:
#     def __init__(self, get_response):
#         self.get_response = get_response
        
#     def __call__(self, request, *args, **kwds):
#         user_agent = request.META.get('HTTP_USER_AGENT', '').lower
        
#         # проверка на мобильное устройство
#         request.is_mobile = any(x in user_agent for x in [
#             'mobile', 'android', 'iphone', 'ipad', 'blackberry'
#         ])
        
#         # проверка на пк
#         request.is_tablet = 'ipad' in user_agent or 'android' in user_agent and 'mobile' not in user_agent
        
#         response = self.get_response(request)
#         return response
    
        # response = self.get_response(request)
        # if request.mobile:
        #     prefix = "mobile/"
        # else:
        #     prefix = "full/"
        # response.template_name = prefix + response.template_name
        # return response