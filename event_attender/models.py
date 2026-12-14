from django.db import models

# Create your models here.
import uuid
from datetime import *

class Profile(models.Model):
    Profile_id  =models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    Full_name   =models.CharField(max_length=50,null=False,blank=False)
    City        =models.CharField(max_length=150,null=False,blank=False)
    Bio         =models.TextField(null=True,blank=True)
    Profile_image =models.ImageField(upload_to='profile_pic/',null=True,blank=True)
    Mobile      =models.CharField(max_length=10,null=False,blank=False)
    Email       =models.EmailField(max_length=150,null=False,blank=False)
    Profile_user=models.CharField(max_length=50,null=False,blank=False)
    Profile_password=models.CharField(max_length=50,null=False,blank=False)
    Prefered_Event_category=models.ManyToManyField('EventCategories',null=True,blank=True)
    Total_registred_events =models.IntegerField(default=0)
    created_at  =models.DateTimeField(auto_now_add=True)
    updated_at  =models.DateTimeField(default=datetime.now())
    profile_status  =models.BooleanField(default=True)
    
    def __str__(self):
        return str(self.Full_name)
    
class EventCategories(models.Model):
    Category_id    =models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    Category_name  =models.CharField(max_length=50,null=False,blank=False)
    Category_image =models.ImageField(upload_to='category_image/',null=True,blank=True)
    Category_info  =models.TextField(null=True,blank=True)
    Total_event    =models.IntegerField(default=0)
    Created_at     =models.DateTimeField(auto_now_add=True)
    Category_status  =models.BooleanField(default=True)
    
    def __str__(self):
        return str(self.Category_name)
    

class Events(models.Model):
    Event_id       =models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    Event_category =models.ForeignKey(EventCategories,on_delete=models.CASCADE,related_name='events')
    Event_Organizer =models.ForeignKey('EventOrganizer',on_delete=models.CASCADE,related_name='events')
    Event_title     =models.CharField(max_length=350,null=False,blank=False)
    Event_thumnail  =models.ImageField(upload_to='event_thumnail/',null=True,blank=True)
    Event_banner   =models.ImageField(upload_to='event_banner/',null=True,blank=True)
    Venue_at       =models.ForeignKey('Venues',on_delete=models.CASCADE,related_name='venues',null=True,blank=True)
    Event_info     = models.TextField(null=True,blank=True)
    Event_entrance_price  =models.DecimalField(default=0,max_digits=6,decimal_places=2)
    Event_start_date_time =models.DateTimeField(default=datetime.now())
    Event_end_date_time   =models.DateTimeField(default=datetime.now())
    Event_address   =models.CharField(max_length=150,null=False,blank=False)
    Event_location_link =models.URLField(blank=True,null=True,max_length=2000)
    Event_status   =models.BooleanField(default=True)
    Review_count   =models.IntegerField(default=0)
    Event_available_seats =models.IntegerField(default=0)
    Event_total_registers =models.IntegerField(default=0)
    Registration_deadline =models.DateTimeField(default=datetime.now())
    Created_at     =models.DateTimeField(auto_now_add=True)
    Updated_at     =models.DateTimeField(default=datetime.now())
    Event_status  =models.BooleanField(default=True)
    
    def __str__(self):
        return str(self.Event_title)

class EventOrganizer(models.Model):
    Organizer_id      =models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    Organization_name =models.CharField(max_length=50,null=False,blank=False)
    Organization_logo =models.ImageField(upload_to='organizer_logo/',null=True,blank=True)
    Organization_bio  =models.TextField(null=True,blank=True)
    Contact_mobile    =models.CharField(max_length=10,null=False,blank=False)
    Contact_email     =models.EmailField(max_length=150,null=False,blank=False)
    Organizer_user    =models.CharField(max_length=100,null=False,blank=False)
    Organizer_password    =models.CharField(max_length=50,null=False,blank=False)
    Organization_website =models.CharField(blank=True,null=True)
    Organization_status =models.BooleanField(default=True)
    Created_at     =models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return str(self.Organization_name)

class EventReviews(models.Model):
    Review_id         =models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    Event_id          =models.ForeignKey(Events,on_delete=models.CASCADE)
    Attendee_id       =models.ForeignKey(Profile,on_delete=models.CASCADE)
    Review_message    =models.TextField(null=True,blank=True)
    Ratings           =models.IntegerField(default=0)
    Review_date_time  =models.DateTimeField(auto_now_add=True)
    Updated_at        =models.DateTimeField(default=datetime.now())
    

class MyRegistrations(models.Model):
    Registration_id           =models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    Attendee_id               =models.ForeignKey(Profile,on_delete=models.CASCADE,related_name='attendee')
    Event_id                  =models.ForeignKey(Events,on_delete=models.CASCADE)
    Ticket_Sno                =models.IntegerField(default=0,null=True,blank=True)
    First_name                =models.CharField(max_length=50,null=False,blank=False)
    Last_name                 =models.CharField(max_length=50,null=False,blank=False)
    Mobile                    =models.CharField(max_length=10,null=False,blank=False)
    Email                     =models.EmailField(max_length=150,null=False,blank=False)
    Price_per_ticket          =models.DecimalField(default=0,max_digits=6,decimal_places=2)
    No_of_tickets             =models.IntegerField(default=0)
    Total_price               =models.DecimalField(default=0,max_digits=6,decimal_places=2)
    Payments=[
        ('COD','Cash On Delivery'),
        ('UPI','Phone pay,google pay,paytm')
    ]
    Payment_method            =models.CharField(max_length=50,choices=Payments,default='COD')
    Tk_status=[
            ('Present','Confirmation'),
            ('Past','Used'),
            ('Cancel','Cancelled')
        ]
    Ticket_status             =models.CharField(max_length=50,choices=Tk_status,default='Present')
    Tk_type=[
                ('Silver','Silver'),
                ('Diamond','Diamond'),
                ('Platinum','Platinum')
            ]
    Ticket_type              =models.CharField(max_length=50,choices=Tk_type,default='Silver')
    Registration_date         =models.DateTimeField(auto_now_add=True)
    Updated_date             =models.DateTimeField(default=datetime.now())
    

class Application_reviews(models.Model):
    Review_id             =models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    Review_message        =models.TextField(null=True,blank=True)
    Reviewer_name         =models.CharField(max_length=50,null=False,blank=False)
    Reviewer_designation  =models.CharField(max_length=50,null=False,blank=False)
    Review_rating         =models.IntegerField(default=0)
    Review_status         =models.BooleanField(default=True)
    Review_date_time      =models.DateTimeField(auto_now_add=True)
    Updated_date_time     =models.DateTimeField(default=datetime.now())


class Venues(models.Model):
    Venue_id=models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    Venue_at=models.CharField(max_length=50,null=False,blank=False,verbose_name='Venue Name')
    Venue_picture = models.ImageField(upload_to='Venue_image/',null=True,blank=True)
    Venue_banner = models.ImageField(upload_to='Venue_banner/',null=True,blank=True)
    Address=models.CharField(max_length=100,null=False,blank=False)
    Max_capacity=models.IntegerField(default=0)
    parking_slots=models.IntegerField(default=0)
    Venue_info=models.TextField(null=True,blank=True)
    Venue_status=models.BooleanField(default=True)
    Created_at=models.DateTimeField(auto_now_add=True)
    Updated_at=models.DateTimeField(default=datetime.now())

class Venue_reviews(models.Model):
    Review_id         =models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    Venue          =models.ForeignKey(Venues,on_delete=models.CASCADE)
    Reviewer_name=models.CharField(max_length=50,null=False,blank=False)
    Review_message    =models.TextField(null=True,blank=True)
    Reviewer_designation=models.CharField(max_length=50,null=False,blank=False)
    review_Ratings           =models.IntegerField(default=0)
    review_status=models.BooleanField(default=True)
    Review_date_time  =models.DateTimeField(auto_now_add=True)
    Updated_at        =models.DateTimeField(default=datetime.now())