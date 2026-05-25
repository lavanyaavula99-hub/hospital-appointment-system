from django.db import models

class Doctor(models.Model):
    name = models.CharField(max_length=100)
    specialization = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Appointment(models.Model):
    name = models.CharField(max_length=100)
    disease = models.CharField(max_length=100)
    date = models.DateField()
    status=models.CharField(max_length=20,default='confirmed')


    def __str__(self):
        return self.name