from django.db import models

class StudentRecord(models.Model):
    student_id = models.CharField(max_length=10, unique=True)
    full_name = models.CharField(max_length=200)
    course = models.CharField(max_length=100)
    year_level = models.IntegerField()
    date_registered = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"ID: {self.student_id}, Name: {self.full_name}, Course: {self.course}, Year Level: {self.year_level}"
