from django.db import models
from django.contrib.auth.models import AbstractUser
import uuid
from django.core.exceptions import ValidationError

# - id, expression, result, timestamp, variables_used (JSON)
# Create your models here.
class Calculations(models.Model):
    id = models.IntegerField(primary_key=True) 
    expression = models.CharField(max_length=200)
    result = models.CharField(max_length=200)
    timestamp = models.DateTimeField(auto_now_add=True)

