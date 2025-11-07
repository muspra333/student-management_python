from django.contrib.auth.models import User
from django.db import models

class Student(models.Model):
    regno = models.CharField(max_length=20, unique=True)  # <--- confirm this exists
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    department = models.CharField(max_length=100)
    year = models.CharField(max_length=10)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Teacher(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    teacher_id = models.CharField(max_length=20, unique=True)

    def __str__(self):
        return self.user.username