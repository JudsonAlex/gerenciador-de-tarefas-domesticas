from django.contrib.auth.models import AbstractUser
from django.db import models

# Create your models here.

class CustomUser(AbstractUser):
    MASCULINO, FEMININO, OUTRO = [index for index in range(3)]
    SEX_CHOICES = (
        (MASCULINO, 'Masculino'),
        (FEMININO, 'Feminino'),
        (OUTRO, 'Outro')
    )
    sexo = models.PositiveSmallIntegerField(choices=SEX_CHOICES, default=MASCULINO, verbose_name='Sexo' )
    

