from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    bonus = models.IntegerField(default=0)
    allowed_attempts = models.IntegerField(default=1)

    def __str__(self):
        return self.username