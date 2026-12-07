from django.contrib import admin,messages
from AppointmentApp.models import Appointment
from django.utils import timezone
from datetime import timedelta
# Register your models here.
class AppointmentInline(admin.TabularInline):
    model=Appointment
    fields=("appointment_date","doctor","duration_minutes","status")
    
class AppointmentDateFilter(admin.SimpleListFilter):
    title="date RDV"
    parameter_name='date_range'
    def lookups(self, request, model_admin):
        return [
            ('today',"Aujourd'hui"),
            ('week',"Cette Semaine"),
            ('Upcoming',"A venir")
        ]
    def queryset(self,request,queryset):
        today=timezone.localdate()
        if self.value()=='today':
            return queryset.filter(appointment_date__date=today)
        if self.value()=='week':
            monday=today-timedelta(days=today.weekday())
            sunday=monday+timedelta(days=6)
            return queryset.filter(appointment_date__date__range=(monday,sunday))
        elif self.value()=='Upcoming':
            return queryset.filter(appointment_date__gt=timezone.now())
        return queryset
@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display=(
        "reason",
        "prescription",
        "status","doctor",
        "appointment_date","created_at"
    )
    fieldsets=(
        ("Participants",{'fields':('doctor','patient')}),
        ("Planification",{'fields':
            ('appointment_date','duration_minutes','status')}),
        ('Dossier',{'fields':('reason','prescription')}),
        ('Suivi',{'fields':('created_at','updated_at')}),
        # (None,{'fields':('created_at','updated_at')})
    )
    readonly_fields=('created_at','updated_at')
    list_per_page=1
    # ordering=['-appointment_date','-reason']
    ordering=['appointment_date']
    list_filter=['doctor',"status",AppointmentDateFilter]
    search_fields=['status',]
    actions=['ConfirmerRDV','AnnulerRDV']
    @admin.action(description="Confirmer RDV")
    def ConfirmerRDV(self,request,queryset):
        update=queryset.update(status=Appointment.Status.CONFIRMED,updated_at=timezone.now())
        self.message_user(request,f"{update} rendez-vous confirmé(s).",messages.SUCCESS)
    @admin.action(description="Annuler RDV")
    def AnnulerRDV(self,request,queryset):
            update=queryset.update(status="CANCELLED",updated_at=timezone.now())
            self.message_user(request,f"{update} rendez-vous annulé(s).",messages.SUCCESS)
# admin.site.register(Appointment,AppointmentAdmin)