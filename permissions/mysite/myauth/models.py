"""
Определение моделей приложения myauth.

В этом модуле реализуется модель Profile для расширения стандартной пользовательской модели Django.
Profile связан с пользователем через связь "один к одному" (OneToOneField)
и может содержать дополнительные данные о пользователе.
"""

from django.contrib.auth import get_user_model
from django.db import models

class Profile(models.Model):
    """
    Модель профиля пользователя.

    Позволяет расширить стандартную модель пользователя Django дополнительными полями.
    Каждый профиль связан с одним конкретным пользователем через OneToOneField.
    """

    user = models.OneToOneField(
        get_user_model(),
        on_delete=models.CASCADE,
        related_name='profile',
        verbose_name="Пользователь",
        help_text="Пользователь, владеющий этим профилем."
    )
    bio = models.TextField(
        blank=True,
        verbose_name="О себе",
        help_text="Краткая информация о пользователе."
    )
    # Можно добавить здесь любые другие поля, например, фото или дату рождения

    def __str__(self):
        """
        Возвращает строковое представление профиля — имя пользователя.
        """
        return f"Profile for {self.user.username}"

    class Meta:
        verbose_name = "Профиль"
        verbose_name_plural = "Профили"
