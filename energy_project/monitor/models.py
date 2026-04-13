from django.db import models

class Reading(models.Model):
    timestamp = models.DateTimeField()
    voltage = models.IntegerField()
    current = models.FloatField()
    power = models.FloatField()