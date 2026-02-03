from django.db import models
from  user.models import User


# Create your models here.


class HealthReport(models.Model):
    health_report_id = models.AutoField(primary_key=True)
    blood_pressure = models.CharField(max_length=45)
    sugar_level = models.CharField(max_length=45)
    cholesterol_level = models.CharField(max_length=45)
    heart_rate = models.CharField(max_length=45)
    weight = models.CharField(max_length=45)
    height = models.CharField(max_length=45)
    name = models.CharField(max_length=45)
    phonenumber = models.CharField(max_length=45)
    bmi = models.CharField(max_length=45)
    date = models.DateField()
    time = models.TimeField()
    user_id = models.CharField(max_length=45)
    file = models.CharField(max_length=2000)
    reply = models.CharField(max_length=2000)
    status = models.CharField(max_length=45)
    gender = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'health_report'
