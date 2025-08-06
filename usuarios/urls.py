from django.urls import path
from . import views

urlpatterns = [
    path('registro/cliente/', views.registro_cliente, name='registro_cliente'),
    path('registro/parqueadero/', views.registro_parqueadero, name='registro_parqueadero'),
    path('registro/administrador/', views.registro_administrador, name='registro_administrador'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
]
