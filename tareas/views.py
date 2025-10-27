from django.shortcuts import render, redirect
from django.urls import reverse
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import AuthenticationForm
from .forms import TaskForm, RegisterForm
from . import store

# Create your views here.
# Home -> redirige a lista (o login)
def home(request):
    if request.user.is_authenticated:
        return redirect('tareas:lista')
    return redirect('tareas:login_view')

# Registro
def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'Cuenta creada para {username}. Ahora inicia sesión.')
            return redirect('tareas:login_view')
    else:
        form = RegisterForm()
    return render(request, 'tareas/register.html', {'form': form})

# Login
def login_view(request):
    if request.user.is_authenticated:
        return redirect('tareas:lista')

    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'Bienvenido, {user.username}!')
            return redirect('tareas:lista')
    else:
        form = AuthenticationForm()
    return render(request, 'tareas/login.html', {'form': form})

# Logout
def logout_view(request):
    logout(request)
    messages.info(request, 'Has cerrado sesión.')
    return redirect('tareas:login_view')

# Lista de tareas - protegida
@login_required
def lista_tareas(request):
    username = request.user.username
    tareas = store.list_tasks_for_user(username)
    return render(request, 'tareas/lista.html', {'tareas': tareas})

# Detalle de tarea - protegido
@login_required
def detalle_tarea(request, task_id):
    username = request.user.username
    task = store.get_task_for_user(username, task_id)
    if not task:
        messages.error(request, 'Tarea no encontrada o no tienes permisos.')
        return redirect('tareas:lista')
    return render(request, 'tareas/detalle.html', {'task': task})

# Agregar tarea - protegido
@login_required
def agregar_tarea(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            store.add_task_for_user(request.user.username, form.cleaned_data['title'], form.cleaned_data['description'])
            messages.success(request, 'Tarea agregada.')
            return redirect('tareas:lista')
    else:
        form = TaskForm()
    return render(request, 'tareas/agregar.html', {'form': form})

# Eliminar tarea - protegido (confirma por GET; ejecuta en POST)
@login_required
def eliminar_tarea(request, task_id):
    username = request.user.username
    task = store.get_task_for_user(username, task_id)
    if not task:
        messages.error(request, 'Tarea no encontrada o sin permisos.')
        return redirect('tareas:lista')

    if request.method == 'POST':
        store.delete_task_for_user(username, task_id)
        messages.success(request, 'Tarea eliminada.')
        return redirect('tareas:lista')

    return render(request, 'tareas/confirmar_eliminar.html', {'task': task})