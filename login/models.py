from django.db import models
from django.contrib.auth.models import AbstractUser


class Login(models.Model):
    user_cpf = models.CharField(max_length=10)
    user_name = models.CharField(max_length=30)
    senha_name = models.CharField(max_length=30)
    
    def __str__(self):
        return self.user_cpf

