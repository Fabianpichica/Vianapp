from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from .forms import ClienteRegistroForm, ParqueaderoRegistroForm, AdministradorRegistroForm
from django.contrib import messages

# Vista de registro para clientes
def registro_cliente(request):
    if request.method == 'POST':
        form = ClienteRegistroForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Registro exitoso. Ahora puedes iniciar sesión.')
            return redirect('login')
    else:
        form = ClienteRegistroForm()
    return render(request, 'usuarios/registro_cliente.html', {'form': form})

# Vista de registro para parqueaderos
def registro_parqueadero(request):
    if request.method == 'POST':
        form = ParqueaderoRegistroForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Registro exitoso. Ahora puedes iniciar sesión.')
            return redirect('login')
    else:
        form = ParqueaderoRegistroForm()
    return render(request, 'usuarios/registro_parqueadero.html', {'form': form})

# Vista de registro para administradores
def registro_administrador(request):
    if request.method == 'POST':
        form = AdministradorRegistroForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Registro exitoso. Ahora puedes iniciar sesión.')
            return redirect('login')
    else:
        form = AdministradorRegistroForm()
    return render(request, 'usuarios/registro_administrador.html', {'form': form})

# Vista de inicio de sesión
def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')  # Redirige al mapa después de iniciar sesión
        else:
            messages.error(request, 'Usuario o contraseña incorrectos.')
    return render(request, 'usuarios/login.html')

# Vista para cerrar sesión
def logout_view(request):
    logout(request)
    return redirect('landing')
