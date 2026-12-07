from django.urls import path
from . import views
urlpatterns = [
    path('Doctors/',views.AfficheMedecin.as_view()),
    path('Detail/<int:doctor_id>',views.detail_medecin,name="det_Med"),
    path('updatePat/<int:pk>',views.UpdateRDV
         .as_view(),name="Up"),
    path('deleteRDV/<int:pk>',views.DeletRDV
             .as_view(),name="Del")
]
