from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from AppointmentApp.admin import AppointmentInline
from AccountApp.models import *
# Register your models here.
# admin.site.register(User)
@admin.register(Patient)
class PatientAdmin(UserAdmin):
    inlines=[AppointmentInline]
    fieldsets=(
            ("Patient Information",{'fields':('username','password')}),
            ("Dates",{'fields':
                ('birth_date',)}),
        )
admin.site.register(Doctor)
admin.site.register(Speciality)
# admin.site.register(Patient,PatientAdmin)