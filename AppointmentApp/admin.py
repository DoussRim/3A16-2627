from django.contrib import admin
from AppointmentApp.models import Appointment
# Register your models here.
class AppointmentDateFilter(admin.SimpleListFilter):
    title="date RDV"
    parameter_name='date_range'
    def lookups(self, request, model_admin):
        return [
            ('today',"Aujourd'hui"),
            ('week',"Cette Semaine"),
            ('Upcoming',"A venir")
        ]
        
class AppointmentAdmin(admin.ModelAdmin):
    list_display=(
        "reason",
        "prescription",
        "status","doctor",
        "appointment_date","created_at"
    )
    list_per_page=1
    # ordering=['-appointment_date','-reason']
    ordering=['appointment_date']
    list_filter=['doctor',"status",AppointmentDateFilter]
admin.site.register(Appointment,AppointmentAdmin)