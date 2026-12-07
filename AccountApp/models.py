from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinLengthValidator,RegexValidator
from django.utils import timezone
from django.core.exceptions import ValidationError
# from django.core.validators import RegexValidator
# Create your models here.
length_validators=RegexValidator(
    regex=r"^\d{8}$",
    message="Le numéro de Tél doit contenir exactement 8 chiffres"
    )
class Speciality(models.Model):
    name=models.CharField('Spécialité',max_length=100,unique=True)

class User(AbstractUser):
    pass

class Doctor(User):
    license_number=models.CharField(
        "Numéro d'inscription à l'ordre",
        max_length=6,unique=True,
        validators=[MinLengthValidator(
            6,message="Le numéro doit contenir au min 6 caractères")])
    phone=models.CharField(max_length=8,
                           validators=[length_validators])
    specialities=models.ManyToManyField(
        Speciality,
        related_name="doctors",
        blank=True
    )
# def Validate_Date(value):
#     if value >= timezone.localdate():
#         raise ValidationError(
#             "La date doit être antérieur à la date d'aujourd'hui"
#         )
    class Meta:
        # verbose_name="doctor"
        verbose_name_plural="doctor"
class Patient(User):
    national_id=models.CharField(
        'CIN',max_length=8,
        unique=True,
        validators=[length_validators]
    )
    phone=models.CharField(max_length=8,
                               validators=[length_validators])
    # birth_date=models.DateField(validators=[Validate_Date])
    birth_date=models.DateField()
    def clean(self):
        if self.birth_date and self.birth_date >= timezone.localdate():
            raise ValidationError(
            {"birth":"La date doit être >= date sys"}
        )
    class Meta:
        verbose_name="patient"