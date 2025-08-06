from django.urls import path
from . import views

urlpatterns = [
    path('api/lista/', views.lista_parqueaderos_api, name='lista_parqueaderos_api'),
]
