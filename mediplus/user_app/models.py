from django.db import models


class appointment_details(models.Model):
    user_id=models.CharField(max_length=12)
    patientname=models.CharField(max_length=200)
    patientemail=models.CharField(max_length=200)
    patientphone=models.CharField(max_length=200)
    patientage=models.CharField(max_length=200)
    patientgender=models.CharField(max_length=200)
    patientdoctor=models.CharField(max_length=200)
# Create your models here.


