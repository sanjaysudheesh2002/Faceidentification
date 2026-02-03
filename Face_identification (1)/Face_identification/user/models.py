from django.db import models

# Create your models here.

class User(models.Model):
    user_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=45)
    username = models.CharField(max_length=45)
    password = models.CharField(max_length=45)
    phonenumber = models.CharField(max_length=45)
    status = models.CharField(max_length=45)
    file = models.CharField(max_length=200)

    class Meta:
        managed = False
        db_table = 'user'

