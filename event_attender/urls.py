

from django.urls import path
from .views import *

urlpatterns = [
  
    path('',Attendee_login,name='Attendee_login'),
    path('Attendee_registration',Attendee_registration,name='Attendee_registration'),
    path('Index_page',Index_page,name='Index_page'),
    path('All_events',All_events,name='All_events'),
    
    path('My_registrations',My_registrations,name='My_registrations'),
    path('Profile',Profile_page,name='Attendee_profile'),
    path('Event_details/<str:pk>',Event_details,name='Event_details'),
    
    path('Register_form/<str:pk>',Register_form,name='Register_form'),
    path('ticket_download/<str:pk>',ticket_download,name='ticket_download'),
    path('attendee_logout',attendee_logout,name='attendee_logout')
]

