from django.db import models

class Apartment(models.Model):
    title = models.CharField(max_length=100)
    address = models.CharField(max_length=200)
    price = models.IntegerField()
    rooms = models.IntegerField()
    area = models.IntegerField()
    floor = models.IntegerField()
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return self.title
