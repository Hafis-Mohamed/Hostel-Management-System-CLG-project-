from django.db import models

# Create your models here.


class studentregister(models.Model):
    sname=models.CharField(max_length=50,null=True,blank=True)    #student name
    email=models.EmailField(null=True,blank=True)
    phno=models.IntegerField(null=True,blank=True)
    img=models.ImageField(upload_to='student/',null=True,blank=True)   #image of student
    stid=models.CharField(max_length=15,unique=True,null=True,blank=True)     #student id
    paswrd=models.CharField(max_length=8,null=True,blank=True)   #student's password for login
    dob=models.DateField(null=True,blank=True)
    adrs=models.TextField(null=True,blank=True)
    age=models.IntegerField(null=True,blank=True)
    fname=models.CharField(max_length=50,null=True,blank=True)    #father name
    mname=models.CharField(max_length=50,null=True,blank=True)    #mother name
    admno=models.IntegerField(null=True,blank=True)  #admission number of student in college
    jdate=models.DateField(null=True,blank=True)     #date of joining
    dpt=models.CharField(max_length=25,null=True,blank=True)       #department
    bloodgrp=models.CharField(max_length=5,null=True,blank=True)
    GENDER_CHOICES=(
        ('Male','male'),
        ('Female','female'),
        ('Others','others'),
    )
    gender=models.CharField(max_length=15,choices=GENDER_CHOICES)
    parentno=models.IntegerField(null=True,blank=True)
    
    

class parentregister(models.Model):
    pname=models.CharField(max_length=50,null=True,blank=True)
    svname=models.ForeignKey(studentregister,on_delete=models.CASCADE,null=True,blank=True)
    adrs=models.TextField(null=True,blank=True)
    phno=models.IntegerField(null=True,blank=True)
    pid=models.CharField(max_length=15,unique=True,null=True,blank=True)
    pas=models.CharField(max_length=8,null=True,blank=True)
    
from django.db import models

from django.db import models

class MatronRegister(models.Model):
    matron_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    address = models.TextField()
    face_image = models.ImageField(upload_to='matron_images/', blank=True, null=True)

    def __str__(self):
        return self.matron_name

class Notification(models.Model):
    message = models.CharField(max_length=150)  
    student = models.ForeignKey('studentregister', on_delete=models.CASCADE, null=True, blank=True)  
    created_at = models.DateTimeField(auto_now_add=True, null=True, blank=True)  


class Pnotification(models.Model):
    message = models.CharField(max_length=150)  
    parent = models.ForeignKey('parentregister', on_delete=models.CASCADE, null=True, blank=True)  
    created_at = models.DateTimeField(auto_now_add=True, null=True, blank=True)  





    

class MessDetails(models.Model):
    WEEKDAYS = [
        ('Monday', 'Monday'),
        ('Tuesday', 'Tuesday'),
        ('Wednesday', 'Wednesday'),
        ('Thursday', 'Thursday'),
        ('Friday', 'Friday'),
        ('Saturday', 'Saturday'),
        ('Sunday', 'Sunday'),
    ]

    BREAKFAST_CHOICES = [
        ('Putt & kadala', 'Putt & kadala'),
        ('Bread & Butter', 'Bread & Butter'),
        ('Dosa & sambar', 'Dosa & sambar'),
        ('Idli  & chutney', 'Idli  & chutney'),
        ('Idiyappam & egg curry', 'Idiyappam & egg curry'),
        ('Uppumaav & banana', 'Uppumaav & banana'),
        ('Appam & chicken stew', 'Appam & chicken stew'),
        ('Appam & veg curry', 'Appam & veg curry'),
    ]


    LUNCH_CHOICES = [
        ('Meals', 'Meals'),
        ('Meals with fish', 'Meals with fish'),
        ('Biriyani', 'Biriyani'),
        ('Mandhi', 'Mandhi')
    ]

    SNACK_CHOICES = [
        ('Samosa', 'Samosa'),
        ('Pazhampori', 'Pazhampori'),
        ('Biscuits', 'Biscuits'),
        ('Chips', 'Chips'),
        ('Parippuvada', 'Parippuvada'),
        ('Savalavada', 'Savalavada'),
        
    ]

    DINNER_CHOICES = [
        ('Rice & fish Curry', 'Rice & Fish Curry'),
        ('Poratta & beef', 'Poratta & beef'),
        ('Pathiri & veg stew', 'Pathiri & veg stew'),
        ('Noodles', 'Noodles'),
        ('Chapati & chicken curry','Chapati & chicken curry'),
        
    ]

    weekday = models.CharField(max_length=9, choices=WEEKDAYS)
    
    breakfast = models.CharField(max_length=100, choices=BREAKFAST_CHOICES)
    lunch = models.CharField(max_length=100, choices=LUNCH_CHOICES)
    snack = models.CharField(max_length=100, choices=SNACK_CHOICES)
    dinner = models.CharField(max_length=100, choices=DINNER_CHOICES)

    def __str__(self):
        return f"{self.weekday} Mess Details"


    
from django.db import models
from django.contrib.auth.models import User  # If you use Django's built-in user model

class StudentFeedback(models.Model):
    student = models.ForeignKey('studentregister', on_delete=models.CASCADE, related_name='feedbacks')  # Link to student
    feedback_date = models.DateField(auto_now_add=True)  # Date when the feedback was given
    feedback = models.TextField(null=False, blank=False)  # The actual feedback content

    RATING_CHOICES = [
        (1, '1 - Poor'),
        (2, '2 - Fair'),
        (3, '3 - Good'),
        (4, '4 - Very Good'),
        (5, '5 - Excellent'),
    ]
    rating = models.IntegerField(choices=RATING_CHOICES, null=False, blank=False)

    def __str__(self):
        return f"Feedback by {self.student.sname} on {self.feedback_date}"
    
class ParentFeedback(models.Model):
    parent = models.ForeignKey('parentregister', on_delete=models.CASCADE, related_name='feedbacks')  # Link to student
    feedback_date = models.DateField(auto_now_add=True)  # Date when the feedback was given
    feedback = models.TextField(null=False, blank=False)  # The actual feedback content

    RATING_CHOICES = [
        (1, '1 - Poor'),
        (2, '2 - Fair'),
        (3, '3 - Good'),
        (4, '4 - Very Good'),
        (5, '5 - Excellent'),
    ]
    rating = models.IntegerField(choices=RATING_CHOICES, null=False, blank=False)

    def __str__(self):
        return f"Feedback by {self.student.sname} on {self.feedback_date}"




class Rooms(models.Model):
    room_no = models.CharField(max_length=30)
    gender = models.CharField(max_length=25, choices=[('Male', 'male'), ('Female', 'female')])
    max_capacity = models.IntegerField(default=4)
    status = models.BooleanField(default=False)
    students = models.ManyToManyField('studentregister', blank=True, related_name='rooms')
    parents = models.ManyToManyField('parentregister', blank=True, related_name='rooms')  # Added for fee payers
    student_count = models.IntegerField(default=0)
    fees = models.IntegerField()

    def __str__(self):
        return f"Room {self.room_no}"
    

from django.db import models
from django.utils.timezone import now 

class VisitorRequest(models.Model):
    parent = models.ForeignKey(parentregister, on_delete=models.CASCADE)
    date = models.DateTimeField()  # Set default value
    relation = models.CharField(max_length=30)
    message = models.TextField()
    status = models.CharField(
        max_length=30,
        choices=[('Accept', 'accept'), ('Reject', 'reject'), ('Pending', 'pending')],
        default='Pending'  # Fixed typo
    )

# models.py (add this to your existing models file)

class Payment(models.Model):
    parent = models.ForeignKey('parentregister', on_delete=models.CASCADE)
    room = models.ForeignKey('Rooms', on_delete=models.CASCADE, related_name='payment')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    order_id = models.CharField(max_length=100)
    payment_id = models.CharField(max_length=100, null=True, blank=True)
    signature = models.CharField(max_length=200, null=True, blank=True)
    status = models.CharField(max_length=20, default='pending', 
                            choices=[('pending', 'Pending'), ('completed', 'Completed'), ('failed', 'Failed')])
    timestamp = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Payment for Room {self.room.room_no} by {self.parent.pname}"


# Attendance
from django.db import models
from django.utils import timezone

class Attendance(models.Model):
    room = models.ForeignKey('Rooms', on_delete=models.CASCADE, related_name='attendance_records')
    date = models.DateField(default=timezone.now)
    
    def __str__(self):
        return f"Attendance for Room {self.room.room_no} on {self.date}"
    
    class Meta:
        unique_together = ['room', 'date']  # Prevent duplicate attendance records for same room/date

class StudentAttendance(models.Model):
    attendance = models.ForeignKey(Attendance, on_delete=models.CASCADE, related_name='student_records')
    student = models.ForeignKey('studentregister', on_delete=models.CASCADE, related_name='attendance_records')
    is_present = models.BooleanField(default=False)
    remarks = models.TextField(blank=True, null=True)
    
    def __str__(self):
        status = "Present" if self.is_present else "Absent"
        return f"{self.student.name} - {status} on {self.attendance.date}"
    
    class Meta:
        unique_together = ['attendance', 'student']

class LeaveRequest(models.Model):
    student = models.ForeignKey('studentregister', on_delete=models.CASCADE)
    start_date = models.DateField()
    end_date = models.DateField()
    no_days = models.IntegerField()
    reason = models.TextField()
    status = models.CharField(max_length=10, choices=[('Pending', 'Pending'), ('Approved', 'Approved'), ('Denied', 'Denied')], default='Pending')

