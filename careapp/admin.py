from django.contrib import admin

# Register your models here.
from careapp.models import *
admin.site.register(patient)
admin.site.register(MedicalRecord)
