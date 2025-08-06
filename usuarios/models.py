from django.db import models
from django.contrib.auth.models import AbstractUser

class Usuario(AbstractUser):
    TIPO_USUARIO_CHOICES = (
        ('cliente', 'Cliente'),
        ('parqueadero', 'Parqueadero'),
        ('administrador', 'Administrador'),
    )
    tipo_usuario = models.CharField(max_length=20, choices=TIPO_USUARIO_CHOICES)
    # Puedes agregar más campos personalizados aquí

class Cliente(models.Model):
    usuario = models.OneToOneField(Usuario, on_delete=models.CASCADE)
    nombre_completo = models.CharField(max_length=100, blank=True, null=True)
    cedula = models.CharField(max_length=20, blank=True, null=True)
    telefono = models.CharField(max_length=20, blank=True, null=True)
    ciudad = models.CharField(max_length=50, blank=True, null=True)
    placa = models.CharField(max_length=10, blank=True, null=True)
    tipo_vehiculo = models.CharField(max_length=20, choices=[('carro', 'Carro'), ('moto', 'Moto')], blank=True, null=True)

class ParqueaderoPerfil(models.Model):
    usuario = models.OneToOneField(Usuario, on_delete=models.CASCADE)
    nombre = models.CharField(max_length=100, blank=True, null=True)
    cedula_propietario = models.CharField(max_length=20, blank=True, null=True)
    nombre_responsable = models.CharField(max_length=100, blank=True, null=True)
    telefono = models.CharField(max_length=20, blank=True, null=True)
    correo = models.EmailField(blank=True, null=True)
    direccion = models.CharField(max_length=200, blank=True, null=True)
    ciudad = models.CharField(max_length=50, blank=True, null=True)
    barrio = models.CharField(max_length=50, blank=True, null=True)
    cupos_disponibles = models.PositiveIntegerField(default=0, blank=True, null=True)
    horario = models.CharField(max_length=100, blank=True, null=True)
    tarifa_hora = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    latitud = models.FloatField(blank=True, null=True)
    longitud = models.FloatField(blank=True, null=True)
    # Foto y otros campos pueden agregarse después

class Administrador(models.Model):
    usuario = models.OneToOneField(Usuario, on_delete=models.CASCADE)
    nombre_completo = models.CharField(max_length=100, blank=True, null=True)
    cedula = models.CharField(max_length=20, blank=True, null=True)
    telefono = models.CharField(max_length=20, blank=True, null=True)
    # Campos adicionales para administrador
