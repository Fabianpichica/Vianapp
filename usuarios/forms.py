from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import Usuario, Cliente, ParqueaderoPerfil, Administrador

class ClienteRegistroForm(UserCreationForm):
    email = forms.EmailField(required=True)
    nombre_completo = forms.CharField(max_length=100, required=True)
    cedula = forms.CharField(max_length=20, required=True)
    telefono = forms.CharField(max_length=20, required=True)
    ciudad = forms.CharField(max_length=50, required=True)
    placa = forms.CharField(max_length=10, required=False)
    tipo_vehiculo = forms.ChoiceField(choices=[('carro', 'Carro'), ('moto', 'Moto')], required=False)
    class Meta:
        model = Usuario
        fields = ('username', 'email', 'password1', 'password2')
    def save(self, commit=True):
        user = super().save(commit=False)
        user.tipo_usuario = 'cliente'
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
            Cliente.objects.create(
                usuario=user,
                nombre_completo=self.cleaned_data['nombre_completo'],
                cedula=self.cleaned_data['cedula'],
                telefono=self.cleaned_data['telefono'],
                ciudad=self.cleaned_data['ciudad'],
                placa=self.cleaned_data.get('placa'),
                tipo_vehiculo=self.cleaned_data.get('tipo_vehiculo'),
            )
        return user

class ParqueaderoRegistroForm(UserCreationForm):
    email = forms.EmailField(required=True)
    nombre = forms.CharField(max_length=100, required=True)
    cedula_propietario = forms.CharField(max_length=20, required=True)
    nombre_responsable = forms.CharField(max_length=100, required=True)
    telefono = forms.CharField(max_length=20, required=True)
    correo = forms.EmailField(required=True)
    direccion = forms.CharField(max_length=200, required=True)
    ciudad = forms.CharField(max_length=50, required=True)
    barrio = forms.CharField(max_length=50, required=True)
    cupos_disponibles = forms.IntegerField(min_value=0, required=True)
    horario = forms.CharField(max_length=100, required=True)
    tarifa_hora = forms.DecimalField(max_digits=10, decimal_places=2, required=True)
    latitud = forms.FloatField(required=True)
    longitud = forms.FloatField(required=True)
    class Meta:
        model = Usuario
        fields = ('username', 'email', 'password1', 'password2')
    def save(self, commit=True):
        user = super().save(commit=False)
        user.tipo_usuario = 'parqueadero'
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
            ParqueaderoPerfil.objects.create(
                usuario=user,
                nombre=self.cleaned_data['nombre'],
                cedula_propietario=self.cleaned_data['cedula_propietario'],
                nombre_responsable=self.cleaned_data['nombre_responsable'],
                telefono=self.cleaned_data['telefono'],
                correo=self.cleaned_data['correo'],
                direccion=self.cleaned_data['direccion'],
                ciudad=self.cleaned_data['ciudad'],
                barrio=self.cleaned_data['barrio'],
                cupos_disponibles=self.cleaned_data['cupos_disponibles'],
                horario=self.cleaned_data['horario'],
                tarifa_hora=self.cleaned_data['tarifa_hora'],
                latitud=self.cleaned_data['latitud'],
                longitud=self.cleaned_data['longitud'],
            )
        return user

class AdministradorRegistroForm(UserCreationForm):
    email = forms.EmailField(required=True)
    nombre_completo = forms.CharField(max_length=100, required=True)
    cedula = forms.CharField(max_length=20, required=True)
    telefono = forms.CharField(max_length=20, required=True)
    class Meta:
        model = Usuario
        fields = ('username', 'email', 'password1', 'password2')
    def save(self, commit=True):
        user = super().save(commit=False)
        user.tipo_usuario = 'administrador'
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
            Administrador.objects.create(
                usuario=user,
                nombre_completo=self.cleaned_data['nombre_completo'],
                cedula=self.cleaned_data['cedula'],
                telefono=self.cleaned_data['telefono'],
            )
        return user
