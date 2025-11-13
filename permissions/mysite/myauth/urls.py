"""
URL-конфигурация приложения myauth.

Подключается стандартный функционал авторизации Django,
включая views для входа (login), выхода (logout) и регистрацию.
"""

from django.urls import path
from django.contrib.auth import views as auth_views

from .views import AboutMeView, RegisterView

app_name = "myauth"

urlpatterns = [
    path("about-me/", AboutMeView.as_view(), name="about-me"),
    # Регистрация нового пользователя
    path("register/", RegisterView.as_view(), name="register"),
    # View для входа пользователя
    path(
        "login/",
        auth_views.LoginView.as_view(template_name="registration/login.html"),
        name="login",
    ),
    # View для выхода пользователя
    path(
        "logout/",
        auth_views.LogoutView.as_view(next_page="/accounts/login/"),
        name="logout",
    ),
]
