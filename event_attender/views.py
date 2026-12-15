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
        All_events=EventCategories.objects.all()
        context={
            'All_events':All_events
        }
        return render(req,'attendee/index.html',context)
    else:
        return redirect('Attendee_login')

def All_events(req):
    if req.session.get('p_id')!=None:
        All_events=Events.objects.all()
        context={
                'All_events':All_events
        }
        return render(req,'attendee/events.html',context)


def My_registrations(req):
    if req.session.get('p_id')!=None:
        profile_info=Profile.objects.get(Profile_id=req.session.get('p_id'))
        my_reg=MyRegistrations.objects.filter(Attendee_id=req.session.get('p_id')).exists()
        my_events=None
        if my_reg:
            my_events=MyRegistrations.objects.filter(Attendee_id=req.session.get('p_id'),Ticket_status='Present')
        
        if req.method=='GET' and 'upcoming' in req.GET:
            my_events=MyRegistrations.objects.filter(Attendee_id=req.session.get('p_id'),Ticket_status='Present')
            context={
                                'my_events':my_events
                        }
            return render(req,'attendee/active_tickets.html',context)
        if req.method=='GET' and 'past' in req.GET:
            my_events=MyRegistrations.objects.filter(Attendee_id=req.session.get('p_id'),Ticket_status='Past')
            context={
                                'my_events':my_events
                        }
            return render(req,'attendee/past_tickets.html',context)
        if req.method=='GET' and 'cancel' in req.GET:
            my_events=MyRegistrations.objects.filter(Attendee_id=req.session.get('p_id'),Ticket_status='Cancel')
            context={
                                'my_events':my_events
                        }
            return render(req,'attendee/cancelled_tickets.html',context)
        
        if req.method=='POST' and 'cancel' in req.POST:
            
            reg_info=MyRegistrations.objects.get(Registration_id=req.POST.get('reg_id'))
            reg_info.Ticket_status='Cancel'
            reg_info.save()
            return redirect('My_registrations')
        context={
                    'my_events':my_events
            }
        return render(req,'attendee/my_registrations.html',context)

def Profile_page(req):
    if req.session.get('p_id')!=None:
        profile_info=Profile.objects.get(Profile_id=req.session.get('p_id'))
        if req.method=='POST':
            fullname=req.POST.get('fullname')
            profile=req.FILES.get('profile')
         
            username=req.POST.get('username')
            password=req.POST.get('password')
            city=req.POST.get('city')
            mobile=req.POST.get('mobile')
            bio=req.POST.get('bio')
            print(fullname,profile,username,password,city,mobile,bio)
            if profile!=None:
                info=Profile.objects.get(Profile_id=req.session.get('p_id'))
                info.Full_name=fullname
                info.Profile_image=profile
                info.Profile_user=username
                info.Profile_password=password
                info.City=city
                info.Mobile=mobile
                info.Bio=bio
                info.save()
            else:
                Profile.objects.filter(Profile_id=req.session.get('p_id')).update(
                Full_name=fullname,
                Profile_user=username,
                Profile_password=password,
                City=city,
                Mobile=mobile,
                Bio=bio,
                )
            return redirect('Attendee_profile') 
        context={
            'profile_info':profile_info
        }
        return render(req,'attendee/profile.html',context)
    else:
        return redirect('Attendee_login')

from django.http import HttpResponse

def Event_details(req,pk):
    if req.session.get('p_id')!=None:
        event_exists=Events.objects.filter(Event_id=pk).exists()
        event_rev=EventReviews.objects.filter(Event_id=pk)
        if req.method=='POST':
            eventid=req.POST.get('eventid')
            rating=req.POST.get('rating')
            comment=req.POST.get('comment')
            print(rating,comment,eventid)
            EventReviews.objects.create(
                Event_id_id=eventid,
                Attendee_id_id=req.session.get('p_id'),
                Review_message=comment,
                Ratings=rating
            ).save()
            return redirect('Event_details',eventid)
        if event_exists:
            event_details=Events.objects.get(Event_id=pk)
            context={
                'event_details':event_details,
                'event_rev':event_rev
            }
            
            return render(req,'attendee/event_detail.html',context)
        else:
            return  HttpResponse('Invalid Event Details!')

from django.http import HttpResponse


quantity=1
ticket_type='Silver'


def Register_form(req,pk):
    global quantity
    global ticket_type
    if req.session.get('p_id')!=None:
        event=Events.objects.get(Event_id=pk)
        
        if req.method=='GET' and 'increase' in req.GET:
            print('get method')
            quantity+=1
            print('quantity :',quantity)
            
            return HttpResponse(f"{quantity}")
        if req.method=='GET' and 'decrease' in req.GET:
            print('get method')
            if quantity<=1:
                quantity=1
            else:
                quantity-=1
            print('quantity :',quantity)
            
            return HttpResponse(f"{quantity}")
        if req.method=='GET' and 'tk_type' in req.GET:
            print('tk type ;',req.GET)
            tk_type=req.GET.get('tk_type')
            ticket_type=tk_type
            return HttpResponse(f"₹{float(event.Event_entrance_price)*quantity}")
        if req.method=='POST':
            firstname=req.POST.get('firstname')
            lastname=req.POST.get('lastname')
            email=req.POST.get('email')
            mobile=req.POST.get('mobile')
            tk_price=float(event.Event_entrance_price)
            register_tk_type=ticket_type
            No_of_tk=quantity
            Total_price=int(No_of_tk)*tk_price
            print(firstname,lastname,email,mobile,tk_price,register_tk_type,Total_price)
            MyRegistrations.objects.create(
                Attendee_id_id=req.session.get('p_id'),
                Event_id_id=event.Event_id,
                First_name=firstname,
                Last_name=lastname,
                Mobile=mobile,
                Email=email,
                Price_per_ticket=tk_price,
                No_of_tickets=No_of_tk,
                Total_price=Total_price,
                Ticket_type=register_tk_type
            ).save()
       
            
       
        print('velue :',quantity)
        context={
                    'event':event,
                    'quantity':quantity,
                    
            }
        return render(req,'attendee/registration_form.html',context)




def ticket_download(req,pk):
    if req.session.get('p_id')!=None:
       
        my_ticket=MyRegistrations.objects.get(Registration_id=pk)
        context={
                    'my_ticket':my_ticket
            }
        return render(req,'attendee/tk_download.html',context)