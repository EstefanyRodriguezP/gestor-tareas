# 🗂️ Gestor de Tareas – Proyecto Django

Este proyecto fue desarrollado como parte de la **evaluación del módulo de Django** del Bootcamp **Desarrollador Full Stack Python - Skillnest**.  
El objetivo es crear una aplicación web que permita a los usuarios **registrarse, iniciar sesión y gestionar sus tareas personales (crear, ver y eliminar)**.  
Las tareas se manejan **en memoria (sin base de datos persistente)**, enfocándose en la lógica de vistas, formularios y autenticación de Django.

---

## 🚀 Tecnologías utilizadas

- **Python 3.12**
- **Django 5.x**
- **Bootstrap 5** (para estilos y diseño responsivo)
- **HTML / CSS**
- **Entorno virtual de Python (`django_env`)**

---

## 🧩 Estructura del proyecto

```bash
gestor_tareas/
├── gestor_tareas/
│ ├── settings.py
│ ├── urls.py
│ ├── wsgi.py
│ └── init.py
├── tareas/
│ ├── templates/tareas/
│ │ ├── base.html
│ │ ├── lista.html
│ │ ├── detalle.html
│ │ ├── agregar.html
│ │ ├── confirmar_eliminar.html
│ │ ├── login.html
│ │ └── register.html
│ ├── forms.py
│ ├── views.py
│ ├── urls.py
│ └── store.py
├── manage.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Configuración del entorno

### 1. Clonar el repositorio
```bash
git clone git@github.com:EstefanyRodriguezP/gestor-tareas.git
cd gestor-tareas
```
### 2. Crear y activar el entorno virtual
```bash
python -m venv django_env
# En Windows:
django_env\Scripts\activate
# En macOS / Linux:
source django_env/bin/activate
```
### 3. Instalar dependencias
```bash
pip install -r requirements.txt
```
### 4. Configurar variables de entorno
Crea un archivo .env en la raíz del proyecto y agrega lo siguiente:
```bash
DJANGO_SECRET_KEY=dev-secret-key-usa-solo-en-dev
DJANGO_DEBUG=True
DJANGO_ALLOWED_HOSTS=127.0.0.1,localhost
```
### 5. Ejecutar migraciones
```bash
python manage.py makemigrations
python manage.py migrate
```
### 6. Iniciar el servidor
```bash
python manage.py runserver
```
Abre tu navegador en:
👉 http://127.0.0.1:8000

---

## 🔐 Autenticación de usuarios

El sistema utiliza el módulo de autenticación de **Django (`django.contrib.auth`)** y permite:

- 🧾 Registro de nuevos usuarios  
- 🔑 Inicio de sesión y cierre de sesión  
- 🔒 Restricción de acceso con el decorador `@login_required`  

Solo los **usuarios autenticados** pueden ver, crear o eliminar sus propias tareas.

---

## 🧠 Gestión de tareas

Las tareas se almacenan **en memoria**, mediante un diccionario gestionado por usuario.  
Cada usuario tiene su propio listado independiente.

### Funcionalidades:

- 📝 Crear tareas (título y descripción)  
- 📋 Listar tareas propias  
- 🔍 Ver detalle de tarea  
- ❌ Eliminar tarea  

---

## 🎨 Interfaz y plantillas

El diseño utiliza **Bootstrap 5**, con un layout base (`base.html`) y plantillas específicas para:

- 📋 Lista de tareas → `lista.html`  
- 🔍 Detalle de tarea → `detalle.html`  
- ➕ Agregar tarea → `agregar.html`  
- ❌ Confirmación de eliminación → `confirmar_eliminar.html`  
- 🔑 Login → `login.html`  
- 🧾 Registro → `register.html`  

Todas las páginas son **responsivas** y mantienen una estructura **limpia y minimalista**.

---

## 🧾 Pruebas funcionales

Se realizaron pruebas básicas para verificar:

- ✅ Registro, inicio y cierre de sesión  
- ✅ Creación y eliminación de tareas  
- ✅ Restricción de acceso a vistas protegidas  
- ✅ Separación de tareas por usuario  

---

## ⚙️ Configuración de despliegue

Para un entorno de producción (por ejemplo, **Vercel** o **Render**):

1. Configura las variables de entorno en el panel del servidor:

   ```bash
   DJANGO_SECRET_KEY=una-clave-segura
   DJANGO_DEBUG=False
   DJANGO_ALLOWED_HOSTS=tu-dominio.vercel.app
   ```
2. Asegúrate de incluir el archivo requirements.txt y configurar el entry point en gestor_tareas/wsgi.py.

--- 

## 📚 Autor
👩‍💻 Estefany Rodríguez Pérez
Repositorio GitHub: EstefanyRodriguezP

---

## 🧾 Licencia
Este proyecto se entrega con fines educativos, como parte del proceso de evaluación del módulo Django del Bootcamp Full Stack Python.