from django.shortcuts import render
from django.http import HttpResponse
from .models import Appointment
from django.views.generic import ListView,UpdateView,DeleteView,CreateView,DetailView
# Create your views here.
def Hello(request):
    return HttpResponse("Bonjour 3A16 ==> <b>Fi9ouuuuuu!</b>")
def ListAppointment(request):
    # return HttpResponse(Appointment.objects.all())
    contexte=Appointment.objects.all().order_by('reason')#Queryset
    return render(request,template_name="Appointment/liste.html",
                  context={'liste':contexte})
class AfficheAppointment(ListView):
    model=Appointment
    template_name="appointment_list.html"
    context_object_name="liste"
    ordering=['reason']
    # template_name="Appointment/liste.html"
STATUS_LIST={
    "en-attente":Appointment.Status.PENDING,
    "confirme":Appointment.Status.CONFIRMED,
    "annule":Appointment.Status.CANCELLED
}
def rdv_par_status(request,status):
    appointments=Appointment.objects.filter(
        status=STATUS_LIST[status])
    return render(request,"Appointment/rdv_liste.html",
                  {'app':appointments,"stat":status})