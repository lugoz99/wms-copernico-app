import os
from django.conf import settings


def configure_django():
    """Configura Django para usar solo API REST con CORS habilitado"""
    if settings.configured:
        return

    BASE_DIR = os.path.dirname(os.path.dirname(__file__))

    settings.configure(
        DEBUG=True,
        SECRET_KEY="mi-clave-secreta-super-segura",
        DEFAULT_AUTO_FIELD="django.db.models.BigAutoField",
        ALLOWED_HOSTS=["*"],
        ROOT_URLCONF="config.urls",
        USE_TZ=True,
        # Middleware mínimo
        MIDDLEWARE=[
            "corsheaders.middleware.CorsMiddleware",  # Debe ir arriba de CommonMiddleware
            "django.middleware.security.SecurityMiddleware",
            "django.contrib.sessions.middleware.SessionMiddleware",
            "django.middleware.common.CommonMiddleware",
        ],
        # Base de datos
        DATABASES={
            "default": {
                "ENGINE": "django.db.backends.mysql",
                "NAME": os.getenv("DB_DATABASE", "wms_management_system"),
                "USER": os.getenv("MYSQL_USER", "jonathanA"),
                "PASSWORD": os.getenv("MYSQL_PASSWORD", "password"),
                "HOST": "mysql",
                "PORT": "3306",
            }
        },
        # Apps
        INSTALLED_APPS=[
            "django.contrib.sessions",
            "django.contrib.contenttypes",
            "django.contrib.auth",  # necesario para permisos y User
            "django.contrib.staticfiles",
            "rest_framework",
            "corsheaders",  # <- Habilita CORS
            "app",  # Tu app principal
        ],
        # Sessions
        SESSION_ENGINE="django.contrib.sessions.backends.db",
        # Archivos estáticos (opcional)
        STATIC_URL="/static/",
        STATICFILES_DIRS=[os.path.join(BASE_DIR, "app", "static")],
        # Configuración de CORS
        CORS_ALLOWED_ORIGINS=[
            "http://127.0.0.1:3000",
            "http://localhost:3000",  # Frontend Next.js
        ],
        # Para permitir todos los orígenes (solo dev)
        # CORS_ALLOW_ALL_ORIGINS=True,
        # Configuración de DRF
        REST_FRAMEWORK={
            "DEFAULT_PERMISSION_CLASSES": [
                "rest_framework.permissions.AllowAny",
            ],
            "DEFAULT_AUTHENTICATION_CLASSES": [
                "rest_framework.authentication.SessionAuthentication",
                "rest_framework.authentication.BasicAuthentication",
            ],
            "DEFAULT_RENDERER_CLASSES": [
                "rest_framework.renderers.JSONRenderer",
            ],
        },
    )
