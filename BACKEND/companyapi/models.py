from django.db import models

# Create your models here.
#Comany Model
class company(models.Model):
    company_id=models.AutoField(primary_key=True)
    name=models.CharField(max_length=100)
    location=models.CharField(max_length=100)
    about=models.TextField()
    type=models.CharField(max_length=50,choices=(('it','it'),
                                                 ('non-it','non-it'),
                                                 ('govt','govt')))
    added_date=models.DateTimeField(auto_now_add=True)
    active=models.BooleanField(default=True)