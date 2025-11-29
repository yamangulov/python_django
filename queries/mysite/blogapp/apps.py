from django.apps import AppConfig


class BlogappConfig(AppConfig):
    """
    Конфигурация приложения blogapp.

    Используется Django для регистрации и настройки приложения
    в рамках текущего проекта.
    """

    default_auto_field = 'django.db.models.BigAutoField'
    name = 'blogapp'
