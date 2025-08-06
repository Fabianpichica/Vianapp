from django.shortcuts import render
from django.http import JsonResponse
from usuarios.models import ParqueaderoPerfil

# Create your views here.

def lista_parqueaderos_api(request):
    parqueaderos = ParqueaderoPerfil.objects.filter(usuario__tipo_usuario='parqueadero')
    data = [
        {
            'nombre': p.nombre,
            'latitud': p.latitud,
            'longitud': p.longitud,
            'cupos_disponibles': p.cupos_disponibles,
        }
        for p in parqueaderos
    ]
    return JsonResponse(data, safe=False)
