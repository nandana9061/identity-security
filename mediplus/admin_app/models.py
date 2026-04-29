from django.db import models

class doctor_details(models.Model):
    doctorphoto=models.ImageField()
    doctorname=models.CharField(max_length=100)
    doctoremail=models.CharField(max_length=100)
    doctorphone=models.CharField(max_length=100)
    hours=models.CharField(max_length=100)
    payment=models.CharField(max_length=100)
    specilalisation=models.CharField(max_length=100)



class OTP(models.Model):
    email = models.CharField(max_length=200)
    otp = models.CharField(max_length=6)
    created_at = models.DateTimeField(auto_now_add=True)

    def is_expired(self):
        from django.utils import timezone
        return (timezone.now() - self.created_at).seconds > 300  # 5 minutes
# Create your models here.
