from django.contrib import admin
from . models import Patient
from .models import Doctor  

admin.site.register(Doctor)
admin.site.register(Patient)
