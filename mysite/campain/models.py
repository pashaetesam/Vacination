from django.db import models
from center.models import Center
from vaccine.models import Vaccine  
from django.contrib.auth import get_user_model

User = get_user_model()


class Campaign(models.Model):
    center = models.ForeignKey(Center, on_delete=models.CASCADE)
    vaccine = models.ForeignKey(Vaccine, on_delete=models.CASCADE)
    start_date = models.DateField(null=True)
    end_date = models.DateField(null=True)
    agents = models.ManyToManyField(User, blank=True, related_name='campaign_agents')   

    

    def __str__(self):
        return f" {self.vaccine.name.upper()} - {self.center.name.upper()}"

# Create your models here.
class Slot(models.Model):
    campaign = models.ForeignKey(Campaign, on_delete=models.CASCADE)
    date = models.DateField(null=True,blank=True)
    start_time = models.TimeField(null=True,blank=True)
    end_time = models.TimeField(null=True,blank=True)
    max_capacity = models.PositiveIntegerField(default=0, null=True, blank=True)
    reserved = models.PositiveIntegerField(default=0, null=True, blank=True)   


    def __str__(self):
        return f"{self.campaign} - {self.date} {self.start_time} to {self.end_time}" 
