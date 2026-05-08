from django.db import models
from django.contrib.auth.models import User

# Departments list
departments = [
    ('Cardiologist', 'Cardiologist'),
    ('Dermatologists', 'Dermatologists'),
    ('Emergency Medicine Specialists', 'Emergency Medicine Specialists'),
    ('Allergists/Immunologists', 'Allergists/Immunologists'),
    ('Anesthesiologists', 'Anesthesiologists'),
    ('Colon and Rectal Surgeons', 'Colon and Rectal Surgeons'),
]

# ---------------------- Doctor ----------------------
class Doctor(models.Model):
    id = models.BigAutoField(primary_key=True)
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    address = models.CharField(max_length=200)
    profile_pic = models.ImageField(upload_to='doctor_pics/', null=True, blank=True)
    mobile = models.CharField(max_length=15)
    status = models.BooleanField(default=False)
    department = models.CharField(max_length=100, choices=departments)

    def __str__(self):
        return f"{self.user.first_name} ({self.department})"

    @property
    def get_name(self):
        return f"{self.user.first_name} {self.user.last_name}"

    @property
    def get_id(self):
        return self.user.id


# ---------------------- Patient ----------------------
class Patient(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    profile_pic = models.ImageField(upload_to='profile_pic/PatientProfilePic/', null=True, blank=True)
    address = models.CharField(max_length=100)
    mobile = models.CharField(max_length=20)
    symptoms = models.CharField(max_length=100)
    assignedDoctorId = models.PositiveIntegerField(null=True)
    admitDate = models.DateField(auto_now=True)
    status = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.user.first_name} ({self.symptoms})"

    @property
    def get_name(self):
        return f"{self.user.first_name} {self.user.last_name}"

    @property
    def get_id(self):
        return self.user.id


# ---------------------- Appointment ----------------------
class Appointment(models.Model):
    patientId = models.PositiveIntegerField(null=True)
    doctorId = models.PositiveIntegerField(null=True)
    patientName = models.CharField(max_length=40, null=True)
    doctorName = models.CharField(max_length=40, null=True)
    appointmentDate = models.DateField(auto_now=True)
    description = models.TextField(max_length=500)
    status = models.BooleanField(default=False)

    def __str__(self):
        return f"Appointment: {self.patientName} with {self.doctorName}"


# ---------------------- Patient Discharge ----------------------
class PatientDischargeDetails(models.Model):
    patientId = models.PositiveIntegerField(null=True)
    patientName = models.CharField(max_length=40)
    assignedDoctorName = models.CharField(max_length=40)
    address = models.CharField(max_length=1000)
    mobile = models.CharField(max_length=20, null=True)
    symptoms = models.CharField(max_length=100, null=True)

    admitDate = models.DateField()
    releaseDate = models.DateField()
    daySpent = models.PositiveIntegerField()

    roomCharge = models.PositiveIntegerField()
    medicineCost = models.PositiveIntegerField()
    doctorFee = models.PositiveIntegerField()
    OtherCharge = models.PositiveIntegerField()
    total = models.PositiveIntegerField()

    def __str__(self):
        return f"Discharge Summary: {self.patientName}"
