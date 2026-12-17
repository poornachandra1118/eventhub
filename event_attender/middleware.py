from django.shortcuts import render

class My_custom_error_handling:
    def __init__(self,get_response):
        self.get_response=get_response
        
    def __call__(self,req):
        response=self.get_response(req)
        
        if response.status_code == 404:
            return render(req,'attendee/404.html')
        return response