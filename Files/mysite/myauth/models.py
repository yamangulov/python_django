"""
models.py

Модели приложения myauth.

Модель Profile расширена полем avatar для хранения аватара пользователя.
Добавлена функция для загрузки аватара в папку с использованием pk пользователя.
"""

from django.contrib.auth.models import User
from django.db import models


def user_avatar_upload_path(instance, filename):
    """
    Возвращает путь для сохранения аватара пользователя.
    Путь имеет вид: 'avatars/user_<pk>/<filename>', где <pk> - идентификатор пользователя.
    """
    return f"avatars/user_{instance.user.pk}/{filename}"


class Profile(models.Model):
    """
    Модель профиля пользователя, связана с User через OneToOneField.
    Содержит дополнительную информацию: био, согласие, аватар (изображение).
    """
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    bio = models.TextField(max_length=500, blank=True)
    agreement_accepted = models.BooleanField(default=False)
    avatar = models.ImageField(
        upload_to=user_avatar_upload_path,
        blank=True,
        null=True,
        help_text="Аватар пользователя"
    )

    def __str__(self):
        return f"Profile for {self.user.username}"
