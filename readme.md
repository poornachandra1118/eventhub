Models:
------

PROFILE:
-------
=>profile_id  String/UUID
=>Full_name   String
=>City        String
=>Bio         Text
=>Profile_image Image
=>Mobile      String
=>Email       email
=>Prefered Event category   ManyToMany
=>Total_registred_events Int
=>created_at  datetime
=>updated_at  datetime


EVENT CATEGORY:

-------------
=>Category_id    String/UUID
=>Category_name  String
=>Category_image Image
=>Category_info  Text
=>Total_event    Int
=>Created_at     Datetime
=>Category_status Boolean  

EVENTS:
-------
=>Event_id       String/UUID
=>Event_category Foreign key
=>Event_Organizer Foreign key
=>Event_title    String
=>Event_thumnail Image
=>Event_banner   Image
=>Event_info     Text 
=>Event_entrance_price Decimal
=>Event_date_time datetime
=>Event_end_date_time datetime
=>Event_address  String
=>Event_location_link URl
=>Event_status   Boolean
=>Review_count   Int
=>Event_available_seats Int
=>Event_total_registers Int
=>Registration_deadline datetime
=>Created_at     datetime
=>Updated_at     datetime


ORGANIZER:
---------
=>Organizer_id      String/UUID
=>Organization_name String
=>Organization_logo Image
=>Organization_bio  Text
=>Contact_mobile    String
=>Contact_email     Email
=>Organization_website URl
=>Organization_status Boolean


EVENT REVIEWS:
-------------
=>Review_id         String/UUID
=>Event_id          Foreign Key
=>Attendee_id       Foreign Key
=>Review_message    Text
=>Ratings           Int
=>Review_date_time  datetime
=>Updated_at        datetime


MY REGISTRATIONS:
----------------
=>Registration_id           String/UUID
=>Attendee_id               Foreign Key
=>Event_id                  Foreign Key
=>Registration_date         Datetime
=>First_name                String
=>Last_name                 String
=>Mobile                    String
=>Email                     Email
=>Price_per_ticket          Decimal
=>No_of_tickets             Integer
=>Total_price               Decimal
=>Payment_method            Choice:default:COD
=>Ticket_status             Choice : Confirmation |Used|Cancelled.
=>Ticket_type               Choice :Silver/Diamond/Platinum
=>Updated_date              Datetime



REVIEWS:
--------
Review_id             String/UUID
Review_message        Text
Reviewer_name         String
Reviewer_designation  String
Review_rating         Int
Review_status         boolean
Review_date_time      Datetime
Updated_date_time     Datetime



Total Tables :7


for files install pillow module:
--------------------------------

cmd:
----
(my_env) C:\Users\HP\OneDrive\Desktop\NIT(Batches)\Django\Finall_project\Event_hub>pip freeze
asgiref==3.13.0
Django==6.1.4
sqlparse==0.6.1
tzdata==2026.6

(my_env) C:\Users\HP\OneDrive\Desktop\NIT(Batches)\Django\Finall_project\Event_hub>pip install pillow
Collecting pillow
  Obtaining dependency information for pillow from https://files.pythonhosted.org/packages/ff/cd/73a79ecdc822076002eb24b5e1e4a530b0bb5310fcb6d239abbec877110b/pillow-13.0.0-cp312-cp312-win_amd64.whl.metadata
  Using cached pillow-13.0.0-cp312-cp312-win_amd64.whl.metadata (9.3 kB)
Using cached pillow-13.0.0-cp312-cp312-win_amd64.whl (7.3 MB)
Installing collected packages: pillow
Successfully installed pillow-13.0.0

[notice] A new release of pip is available: 23.2.1 -> 26.3
[notice] To update, run: python.exe -m pip install --upgrade pip


migrate and makemigrations:
--------------------------

(my_env) C:\Users\HP\OneDrive\Desktop\NIT(Batches)\Django\Finall_project\Event_hub>python manage.py makemigrations
System check identified some issues:

WARNINGS:
event_attender.Profile.Prefered_Event_category: (fields.W340) null has no effect on ManyToManyField.
Migrations for 'event_attender':
  event_attender\migrations\0001_initial.py
    + Create model Application_reviews
    + Create model EventCategories
    + Create model EventOrganizer
    + Create model Events
    + Create model Profile
    + Create model MyRegistrations
    + Create model EventReviews

(my_env) C:\Users\HP\OneDrive\Desktop\NIT(Batches)\Django\Finall_project\Event_hub>python manage.py migrate
System check identified some issues:

WARNINGS:
event_attender.Profile.Prefered_Event_category: (fields.W340) null has no effect on ManyToManyField.
Operations to perform:
  Apply all migrations: admin, auth, contenttypes, event_attender, sessions
Running migrations:
  Applying contenttypes.0001_initial... OK
  Applying auth.0001_initial... OK
  Applying admin.0001_initial... OK
  Applying admin.0002_logentry_remove_auto_add... OK
  Applying admin.0003_logentry_add_action_flag_choices... OK
  Applying contenttypes.0002_remove_content_type_name... OK
  Applying auth.0002_alter_permission_name_max_length... OK
  Applying auth.0003_alter_user_email_max_length... OK
  Applying auth.0004_alter_user_username_opts... OK
  Applying auth.0005_alter_user_last_login_null... OK
  Applying auth.0006_require_contenttypes_0002... OK
  Applying auth.0007_alter_validators_add_error_messages... OK
  Applying auth.0008_alter_user_username_max_length... OK
  Applying auth.0009_alter_user_last_name_max_length... OK
  Applying auth.0010_alter_group_name_max_length... OK
  Applying auth.0011_update_proxy_permissions... OK
  Applying auth.0012_alter_user_first_name_max_length... OK
  Applying event_attender.0001_initial... OK
  Applying sessions.0001_initial... OK

(my_env) C:\Users\HP\OneDrive\Desktop\NIT(Batches)\Django\Finall_project\Event_hub>


superuser creation:
-----------------

(my_env) C:\Users\HP\OneDrive\Desktop\NIT(Batches)\Django\Finall_project\Event_hub>python manage.py createsuperuser
System check identified some issues:

WARNINGS:
event_attender.Profile.Prefered_Event_category: (fields.W340) null has no effect on ManyToManyField.
Username (leave blank to use 'hp'): eventhub
Email address: eventhub@gmail.com
Password:
Password (again):
This password is too short. It must contain at least 8 characters.
This password is too common.
This password is entirely numeric.
Bypass password validation and create user anyway? [y/N]: y
Superuser created successfully.

(my_env) C:\Users\HP\OneDrive\Desktop\NIT(Batches)\Django\Finall_project\Event_hub>

username:eventhub
password:1234


Venues:
-----
Venueid          uuid/string
Venueat|name of a venue          string
Venue_image      Image
Address          String
Venue_banner     Image
Max_capacity     Int
Venue_info       Text
parking_slots    Int
Venue_status     Boolean
created_at       datetime
updated_at       datetime









Application overview:
--------------------
EVENT HUB:
---------
Three Panels:
-----------
Admin           :Django Admin 
Organizer       :Organizer application
Attendee        :Attendee  application

Admin :
------
  |-------->Registration and login for organizers and attendee
  |-------->Add the Event Categories 
  |-------->Provide the venue for conducting the events
  |-------->Able to see all the events |live |expire
  |-------->Able to see|modify the Organizer and attendee informations

Organizer:
---------
  |-------->See all the events in EventHub
  |-------->Organizer also also able to book a tickets for an events
  |-------->Able to add the events at a perticular venues.
  |-------->organizer an able to see their events and reviews of an each events 
  |-------->Organizer having their dashboard there able to see the revenue of the past events 

Attendee:
---------
  |-------->Able to see the all events in a home page and also events page
  |-------->see the reviews and able to book a ticket for a selected events
  |-------->able to get a mails and also download a ticket of my registration tickets.
  |--------->see the present,past and cancel tickets also.


technologies and core concepts:
-------------------------------
Html,css,js,python (3.12.x) and django  (6.1.x)

=>htmx 
=>singnals
=>middlewares 
=>smtp mails 



pythonanywhere.com:
------------------
=>inbuild db for an free access 
->doesn't support the free smtp mails 

static files and media files

30 days free access 



git :project 
-------------
create an account in git 
=>cick on the profile 
=>click on repositors
=>create a new repositor
=>once created it will give some steps we can also follow that ,run step 
by step process into your project cmd|terminal


=>git init
=>git add .
=>git commit -m "project 1"
=>git push origin "your repositor origin link"

if we need to change the branch we can also change the branch 
by default it is a master.

Django settings:
----------------
DEBUG = False

ALLOWED_HOSTS = ['*']  
      or 
ALLOWED_HOSTS =['127.0.0.1','localhost','username.pythonanywhere.com']

CSRF_TRUSTED_ORIGINS=['https://username.pythonanywhere.com']

STATIC_URL = '/static/'

STATICFILES_DIRS=[
    BASE_DIR/'static_files'
]

STATIC_ROOT=BASE_DIR/'staticfiles'



MEDIA_URL='/media/'
MEDIA_ROOT=BASE_DIR/'media'

remove the smtp mail options 
and also add the fail_silently=True :when the send_mail() will fails  it dosn't return |raise any errors .

change the default url connection or configur with the generics .



