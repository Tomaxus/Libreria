import os
from pathlib import Path

from dotenv import load_dotenv

# Ubicacion principal del proyecto
BASE_DIR = Path(__file__).resolve().parent.parent

# Carga los valores guardados en el archivo de entorno
load_dotenv(BASE_DIR / ".env")

# Llave que protege las funciones internas de Django
SECRET_KEY = 'django-insecure-m!(rbpe8c*+z^4znt%s6p4$%-0@0-&06p(n5p&+omly^4a(0f-'

# Activa las ayudas para desarrollo
DEBUG = True

# Direcciones permitidas para entrar al proyecto
ALLOWED_HOSTS = []

# Aplicaciones que usa el proyecto
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'django_mongodb_backend',
    'libros',
]

# Funciones que procesan cada solicitud
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

# Archivo que organiza las direcciones principales
ROOT_URLCONF = 'biblioteca_coelho.urls'

# Configuracion de las plantillas HTML
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

# Archivo usado para publicar el proyecto
WSGI_APPLICATION = 'biblioteca_coelho.wsgi.application'

# Bases de datos del proyecto
DATABASES = {
    # SQLite guarda los datos internos de Django
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    },
    # MongoDB guarda los libros y las editoriales
    'mongodb': {
        'ENGINE': 'django_mongodb_backend',
        'NAME': os.environ.get('MONGODB_NAME', 'biblioteca_coelho'),
        'HOST': os.environ['MONGODB_URI'],
    },
}

# Envia los modelos de libros hacia MongoDB
DATABASE_ROUTERS = ['biblioteca_coelho.routers.LibrosRouter']

# Reglas para validar las contraseñas
AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]

# Idioma principal del proyecto
LANGUAGE_CODE = 'en-us'

# Zona horaria usada por el proyecto
TIME_ZONE = 'UTC'

# Activa el manejo de traducciones
USE_I18N = True

# Activa el manejo de fechas con zona horaria
USE_TZ = True

# Direccion de los archivos estaticos
STATIC_URL = 'static/'

# Configuracion del envio de correos durante el desarrollo
MAILERS = {
    'default': {
        'BACKEND': 'django.core.mail.backends.console.EmailBackend',
    },
}
