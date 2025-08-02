from django.db import models
from django.contrib.auth.hashers import make_password

# Create your models here


class Department(models.Model):
    name=models.CharField(max_length=250)

    def __str__(self):
        return self.name


class Designation(models.Model):
    name=models.CharField(max_length=250)

    def __str__(self):
        return self.name


class BasicDetails(models.Model):
    JOB_TYPES = [
        ('Online', 'Online'),
        ('Offline', 'Offline'),
        ('Interns', 'Interns'),
    ]
    profile_pic=models.ImageField(upload_to='profile_pic')
    first_name=models.CharField(max_length=220)
    second_name=models.CharField(max_length=220)
    employee_id=models.CharField(max_length=150,unique=True)
    job_type=models.CharField(max_length=30,choices=JOB_TYPES)
    department=models.ForeignKey(Department,on_delete=models.CASCADE)
    designation=models.ForeignKey(Designation,on_delete=models.CASCADE)
    salary=models.DecimalField(max_digits=10,decimal_places=2)
    email=models.EmailField(unique=True)
    password=models.CharField(max_length=150)

    def save(self,*args,**kwargs):
        self.password=make_password(self.password)
        super().save(*args,**kwargs)
    

class PersonalDetails(models.Model):
    GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Others', 'Others'),
    ]
    employee=models.OneToOneField(BasicDetails,on_delete=models.CASCADE)
    full_address=models.TextField()
    phone=models.CharField(max_length=15)
    emergency_number=models.CharField(max_length=15)
    gender=models.CharField(max_length=30,choices=GENDER_CHOICES)
    nationality=models.CharField(max_length=200)
    blood=models.CharField(max_length=20)
    dob=models.DateField()


class BankDetails(models.Model):
    employee=models.OneToOneField(BasicDetails,on_delete=models.CASCADE)
    account_num=models.CharField(max_length=250)
    ifsc=models.CharField(max_length=250)
    branch_name=models.CharField(max_length=250)
    holder_name=models.CharField(max_length=250)
    document=models.FileField(upload_to='documents/')

