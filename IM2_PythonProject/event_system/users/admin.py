from django.contrib import admin
from .models import User, Staff, Organizer
from .models import Participant

# Register your models here.
admin.site.register(User)
admin.site.register(Staff)
admin.site.register(Organizer)
