from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import HelpRequest,Booking

admin.site.register(HelpRequest)
admin.site.register(Booking)