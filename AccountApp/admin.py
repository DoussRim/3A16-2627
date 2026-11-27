from django.contrib import admin
from AccountApp.models import *
# Register your models here.
admin.site.register(User)
admin.site.register(Doctor)
admin.site.register(Patient)