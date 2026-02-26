from django.db import models

# Create your models here.

class Patient(models.Model):
    fullname = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    dob = models.DateField()
    age = models.IntegerField()
    gender = models.CharField(max_length=100)
    medicalhistory = models.TextField()

    def _str_(self):
        return self.fullname



class Myappointment(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=10)
    datetime = models.DateTimeField()
    department = models.CharField(max_length=30)
    doctor = models.CharField(max_length=10)
    message = models.TextField()


    def _str_(self):
        return self.name





