from django.urls import path,re_path
from . import views
urlpatterns = [
    path('hi/',views.Hello),
    path('liste/',views.ListAppointment),
    path('Affiche/',views.AfficheAppointment.as_view()),
    re_path(r'^redv_liste/(?P<status>en-attente|confirme|annule)/$',views.rdv_par_status)
   
    
]
    