"""
Вьюхи для приложения myauth.

Содержит:
- Страницу "Обо мне"
- Регистрацию пользователей с автоматическим созданием профиля
"""

from django.views.generic import TemplateView, CreateView
from django.urls import reverse_lazy
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import get_user_model
from django.shortcuts import redirect
from django.db import transaction

from .models import Profile

class AboutMeView(TemplateView):
    """
    Страница с информацией о текущем пользователе.
    """
    template_name = "myauth/about-me.html"

class RegisterView(CreateView):
    """
    Представление для регистрации нового пользователя.

    Использует стандартную Django-форму UserCreationForm.
    При успешной регистрации создаёт профиль пользователя.
    """
    form_class = UserCreationForm
    template_name = "myauth/register.html"
    success_url = reverse_lazy("myauth:login")  # После регистрации отправляем на страницу логина

    @transaction.atomic
    def form_valid(self, form):
        """
        После успешной регистрации пользователя создаётся связанный профиль.
        """
        response = super().form_valid(form)
        user = self.object
        # Создаём профиль для нового пользователя (если такой не существует)
        Profile.objects.get_or_create(user=user)
        return response
