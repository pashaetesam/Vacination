from django.db import models

# Create your models here.

class Vaccine(models.Model):
    name = models.CharField("Vaccine Name", max_length=32)
    description = models.TextField("Vaccine Description", max_length=1024)
    number_of_doses = models.IntegerField("Number of Doses", default=1)
    interval = models.IntegerField( default=0, help_text="Interval between doses in days")
    storage_temperature = models.IntegerField(null=True, blank=True, default=0, help_text="Storage temperature in Celsius")
    minimum_age = models.IntegerField( default=0, help_text="Minimum age for vaccination in years")

    def __str__(self):
        return self.name
