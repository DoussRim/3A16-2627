from django.shortcuts import render,get_object_or_404
from django.views.generic import ListView,UpdateView,DeleteView
from .models import Doctor
from django.urls import reverse_lazy
from AppointmentApp.models import Appointment
# Create your views here.
class AfficheMedecin(ListView):
    model=Doctor
    template_name="Doctor/list.html"
    context_object_name="doctors"
    
def detail_medecin(request,doctor_id):
    doctor=get_object_or_404(Doctor,pk=doctor_id)
    appointments=doctor.appointments.select_related('patient')
    return render(request, "Doctor/details.html",
                  {
                      'd':doctor,
                      'app':appointments
                  })
class UpdateRDV(UpdateView):
    model=Appointment
    fields=["appointment_date",'reason']
    template_name="Appointment/Details.html"
class DeletRDV(DeleteView):
    model=Appointment
    success_url=reverse_lazy('det_Med')
