from django.db import models
from usuarios.models import ParqueaderoPerfil

class Parqueadero(models.Model):
    perfil = models.OneToOneField(ParqueaderoPerfil, on_delete=models.CASCADE)
    disponible = models.BooleanField(default=True)
    cupos_disponibles = models.PositiveIntegerField(default=0)
    # Otros campos relevantes para el parqueadero
