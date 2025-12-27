from django.db import models

# Create your models here.
class Reciepe(models.Model):
    name=models.CharField(max_length=100 ,default="Unknown")
    description=models.TextField(default="Unknown")
    image=models.ImageField(upload_to="reciepe")
    