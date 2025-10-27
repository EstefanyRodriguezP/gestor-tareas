from django.urls import path
from . import views

app_name = 'tareas'

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login_view'),
    path('logout/', views.logout_view, name='logout_view'),
    path('mis-tareas/', views.lista_tareas, name='lista'),
    path('tarea/<str:task_id>/', views.detalle_tarea, name='detalle'),
    path('tarea/<str:task_id>/eliminar/', views.eliminar_tarea, name='eliminar'),
    path('agregar/', views.agregar_tarea, name='agregar'),
]