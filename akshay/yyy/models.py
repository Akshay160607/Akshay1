from django.db import models

# Create your models here.
class StudentModel(models.Model):
    name=models.charField(max_length=50)
    dept=models.charField(max_length=50)
    roll=models.IntegerField()
def __str__(self):
    return self.name    