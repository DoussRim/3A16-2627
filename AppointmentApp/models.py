from django.db import models
from django.core.validators import FileExtensionValidator
from django.utils import timezone
from django.core.exceptions import ValidationError
from AccountApp.models import Doctor,Patient
# Create your models here.
class Appointment(models.Model):
    class Status(models.TextChoices):
        PENDING="PENDING","En attente"
        CONFIRMED="CONFIRMED","Confirmé"
        CANCELLED="CANCELLED","Annulé"
    reason=models.TextField('Raison')
    prescription=models.FileField(
        "Ordonnace",
        upload_to="prescription/",
        blank=True,
        validators=[FileExtensionValidator(allowed_extensions=["pdf"])]
        
    )
    status=models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.PENDING)
    duration_minutes=models.PositiveIntegerField(
        'durée(minutes)',default=30)
    appointment_date = models.DateTimeField("date et heure du rendez-vous")
    def clean(self):

        date_changed = self._state.adding or (
            not Appointment.objects.filter(
                pk=self.pk, appointment_date=self.appointment_date
            ).exists()
        )
        if date_changed and self.appointment_date <= timezone.now():
            raise ValidationError(
                {"appointment_date": "Le rendez-vous doit être postérieur à la date et l'heure actuelles."}
            )
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    doctor = models.ForeignKey(
        Doctor,
        on_delete=models.CASCADE,
        # on_delete=models.SET_NULL,
        # null=True
        related_name="appointments",
        verbose_name="praticien",
    )
    patient = models.ForeignKey(
        Patient,
        on_delete=models.CASCADE,
        related_name="appointments",
        verbose_name="demandeur",
    )
    def __str__(self):
         return "le RDV est "+self.reason+" son statut est :"+self.status
    
    