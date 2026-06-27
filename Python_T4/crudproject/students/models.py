from django.db import models

class Student(models.Model):
    name=models.CharField(max_length=200)
    email=models.EmailField()
    course=models.CharField(max_length=150)
    
    def __str__(self):
        return self.name
    
