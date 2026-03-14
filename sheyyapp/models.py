from django.db import models

# Create your models here.
class EmpDetails(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    place = models.CharField(max_length=100)
    position = models.CharField(max_length=100)
    join_date = models.DateField()
    salary = models.IntegerField()
    def __str__(self):
        return self.name
