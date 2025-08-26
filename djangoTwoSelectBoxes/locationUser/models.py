from django.db import models

class Googies(models.Model):
    googiesId = models.IntegerField(primary_key=True)
    googiesName = models.CharField(max_length=255)

class UserGoogies(models.Model): 
    googiesId = models.ForeignKey('Googies', models.DO_NOTHING,)
    userId= models.IntegerField()

