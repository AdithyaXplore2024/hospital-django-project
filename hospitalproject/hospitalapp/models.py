
from django.db import models

class Doctor(models.Model):
    doctor_id=models.IntegerField()
    doctor_name = models.CharField(max_length=100)
    specialization = models.CharField(max_length=100)
    doctor_phone = models.CharField(max_length=20, null=True, blank=True)

    experience  = models.IntegerField(null=True, blank=True)
    consultation_fee = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)

    def __str__(self):
        return self.doctor_name


class Patient(models.Model):
    patient_id=models.IntegerField()
    patient_name = models.CharField(max_length=50)
    patient_phone = models.CharField(max_length=15) 
    gender = models.CharField(max_length=10)
 
    Address = models.CharField(max_length=50)
def __str__(self):
        return f"{self.patient_name} ({self.patient_id})"
