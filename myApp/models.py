from django.db import models
from django.contrib.auth.models import User



class Registration(models.Model):
    name=models.CharField(max_length=100)
    gender=models.CharField(max_length=100)
    dob=models.DateField()
    email=models.CharField(max_length=100)
    phone=models.CharField(max_length=15)
    photo=models.CharField(max_length=100)
    AUTHUSER=models.OneToOneField(User,on_delete=models.CASCADE)

class Course(models.Model):
    title=models.CharField(max_length=100)
    description=models.CharField(max_length=300)
    logo=models.CharField(max_length=100)

class Portion(models.Model):
    COURSE=models.ForeignKey(Course,on_delete=models.CASCADE)
    day_no=models.IntegerField()
    title=models.CharField(max_length=100)
    description=models.CharField(max_length=300)

class Subportion(models.Model):
    PORTION=models.ForeignKey(Portion,on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    description = models.CharField(max_length=300)
    pdf_file=models.CharField(max_length=100)

class Task(models.Model):
    task_title=models.CharField(max_length=100)
    description=models.CharField(max_length=300)
    SUBPORTION=models.ForeignKey(Subportion,on_delete=models.CASCADE)
    type_of_question=models.CharField(max_length=100)
    option1=models.CharField(max_length=100)
    option2=models.CharField(max_length=100)
    option3=models.CharField(max_length=100)
    correctans=models.CharField(max_length=200)

class Taskscore(models.Model):
    date=models.DateField()
    TASK=models.ForeignKey(Task,on_delete=models.CASCADE)
    REGISTRATION=models.ForeignKey(Registration,on_delete=models.CASCADE)
    score=models.FloatField()

class Review(models.Model):
    REGISTRATION = models.ForeignKey(Registration, on_delete=models.CASCADE)
    review=models.CharField(max_length=200)
    rating=models.FloatField()
    date=models.DateField()

class Chatbothistory(models.Model):
    REGISTRATION = models.ForeignKey(Registration, on_delete=models.CASCADE)
    date = models.DateField()
    time=models.TimeField()
    contents=models.CharField(max_length=300)
    is_send_by_user=models.CharField(max_length=100)

class Userselectedcourse(models.Model):
    REGISTRATION = models.ForeignKey(Registration, on_delete=models.CASCADE)
    COURSE = models.ForeignKey(Course, on_delete=models.CASCADE)
    enrolled_date=models.DateField()



