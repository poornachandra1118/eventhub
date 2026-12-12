from django.contrib import admin

# Register your models here.

from .models import *

admin.site.register(Profile)
admin.site.register(EventCategories)
admin.site.register(Events)
admin.site.register(EventOrganizer)

admin.site.register(EventReviews)
admin.site.register(MyRegistrations)
admin.site.register(Application_reviews)

admin.site.register(Venues)
admin.site.register(Venue_reviews)
