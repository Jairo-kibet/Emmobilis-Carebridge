from django.db import models

# Patient Model
class Patient(models.Model):   # Renamed properly (Optional but recommended)
    firstname = models.CharField(max_length=30)
    surname = models.CharField(max_length=20)
    age = models.IntegerField()
    dob = models.DateField()
    phone = models.CharField(max_length=20)  # better than IntegerField
    visithistory = models.DateTimeField()
    medicalhistory = models.TextField()

    def __str__(self):
        return f"{self.firstname} {self.surname}"


# Medical Records Model
class MedicalRecords(models.Model):
    patientname = models.CharField(max_length=20)
    doctor = models.CharField(max_length=20)
    diagnosis = models.TextField()
    email = models.EmailField()

    def __str__(self):
        return self.patientname


class Appointment(models.Model):
    name=models.CharField(max_length=10)
    email=models.EmailField()
    phone=models.CharField(max_length=20)
    datetime=models.DateTimeField()
    department=models.CharField(max_length=20)
    doctor=models.CharField(max_length=20)
    message=models.TextField()

def __str__(self):
       return self.name
