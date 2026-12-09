from django.shortcuts import render,redirect

# Create your views here.

from .models import *
from django.contrib import messages

def Attendee_login(req):
    if req.method=='POST':
        username=req.POST.get('username')
        password=req.POST.get('password')
        is_alive=Profile.objects.filter(Profile_user=username,Profile_password=password).exists()
        if is_alive:
            p_id=Profile.objects.get(Profile_user=username,Profile_password=password).Profile_id
            req.session['p_id']=str(p_id)
            return redirect('Index_page')
    return render(req,'attendee/login.html')

def Attendee_registration(req):
    if req.method=='POST':
        fullname=req.POST.get('fullname')
        profile=req.FILES.get('profile')
        email=req.POST.get('email')
        username=req.POST.get('username')
        password=req.POST.get('password')
        c_password=req.POST.get('c_password')
        city=req.POST.get('city')
        mobile=req.POST.get('mobile')
        bio=req.POST.get('bio')
        print(fullname,profile,email,username,password,c_password,city,mobile,bio)
        if str(password)==str(c_password):
            Profile.objects.create(
                Full_name=fullname,
                City=city,
                Bio=bio,
                Profile_image=profile,
                Mobile=mobile,
                Email=email,
                Profile_user=username,
                Profile_password=password,
            ).save()
            messages.success(req,"Registration Successfully Done!")
        else:
            messages.error(req,"Invalid Registration Details!")
    return render(req,'attendee/register.html')

def Index_page(req):
    if req.session.get('p_id')!=None:
        
        return render(req,'attendee/index.html')
    else:
        return redirect('Attendee_login')

def All_events(req):
    return render(req,'attendee/events.html')


def My_registrations(req):
    return render(req,'attendee/my_registrations.html')

def Profile_page(req):
    if req.session.get('p_id')!=None:
        profile_info=Profile.objects.get(Profile_id=req.session.get('p_id'))
        
        context={
            'profile_info':profile_info
        }
        return render(req,'attendee/profile.html',context)
    else:
        return redirect('Attendee_login')
    

def Event_details(req):
    return render(req,'attendee/event_detail.html')

def Register_form(req):
    return render(req,'attendee/registration_form.html')