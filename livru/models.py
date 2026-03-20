from django.db import models 

class Livru(models.Model):
    titulu = models.CharField(max_length=250)
    autor = models.CharField(max_length=255)
    tinan_publikasaun = models.IntegerField()
    stock = models.IntegerField(default= 0)
    data_aumenta = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.titulu

