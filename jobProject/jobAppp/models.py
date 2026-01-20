from django.db import models
from django.contrib.auth.models import AbstractUser


# Create your models here.


class customUser(AbstractUser):
    USER=[
        ('recruiter','Recruiter'),
        ('seeker','Seeker'),
    ]
    full_name=models.CharField(max_length=100, null=True)
    user_type=models.CharField(choices=USER, max_length=100, null=True)
    profile_pic=models.ImageField(upload_to='Media/' , null=True)
    contact_no=models.CharField(max_length=100, null=True)


class SubjectModel(models.Model):
    DEPT_TYPE=[
        ('Csc' , 'CSC'),
        ('eee' , 'EEE'),
        ('civil' , 'CIVIL'),
    ]
    subject_name=models.CharField(max_length=100, null=True)
    description=models.TextField(null=True)
    dept_type=models.CharField(choices=DEPT_TYPE, max_length=50, null=True)
    credit=models.PositiveIntegerField(null=True)


class seekerProfileModel(models.Model):
    user=models.OneToOneField(customUser, on_delete=models.CASCADE, related_name='seekerProlife', null=True)


class recruiterProfileMdel(models.Model):
    user =models.OneToOneField(customUser, on_delete=models.CASCADE, related_name='recruiterProfile', null=True)


class jobModel(models.Model):

    CATEGORY=[
        ('Full_Time', 'Full Time'),
        ('Part_Time', 'Part Time'),
        ('Remote', 'Remote'),
        ('Internship', 'Internship'),
    ]

    job_title=models.CharField(max_length=200, null=True)
    user_type=models.ForeignKey(customUser, on_delete=models.CASCADE, null=True)
    # openings=models.PositiveIntegerField(null=True)
    job_category=models.CharField(choices=CATEGORY, max_length=100, null=True)
    job_description=models.TextField(null=True)
    # image=models.ImageField(upload_to='Media/' , null=True)
    job_skills_required=models.CharField(max_length=200, null=True)

    company=models.CharField(max_length=100, null=True)
    job_location=models.CharField(max_length=200, null=True)
    salary=models.DecimalField(max_digits=10, decimal_places=2, null=True)
    created_at=models.DateTimeField(auto_now_add=True, null=True)