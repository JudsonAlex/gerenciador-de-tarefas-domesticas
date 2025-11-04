from django.contrib.auth.models import AbstractUser
from django.db import models

# Create your models here.

class CustomUser(AbstractUser):
    MASCULINO, FEMININO, OUTRO, NENHUM = [index for index in range(4)]
    SEX_CHOICES = (
        (MASCULINO, 'Masculino'),
        (FEMININO, 'Feminino'),
        (OUTRO, 'Outro'),
        (NENHUM,'Prefiro não informar')
    )
    sexo = models.PositiveSmallIntegerField(
        choices=SEX_CHOICES,
        default=NENHUM, 
        verbose_name='Sexo' 
    )
    

