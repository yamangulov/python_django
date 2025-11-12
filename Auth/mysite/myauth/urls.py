"""
URL конфигурация для приложения myauth

Подключает стандартные class-based views для входа и выхода пользователя,
а также кастомные views для чтения и установки значений cookies и сессии.

Добавлена страница подтверждения выхода logout-confirm.
"""

from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView
from . import views

app_name = 'myauth'


class CustomLogoutView(LogoutView):
    """
    Наследник стандартного LogoutView.

    Выполняет выход пользователя и перенаправляет на страницу входа.
    """
    next_page = '/auth/login/'


urlpatterns = [
    path('login/', LoginView.as_view(
        template_name='myauth/login.html',
        redirect_authenticated_user=True,
    ), name='login'),

    path('logout-confirm/', views.LogoutConfirmView.as_view(), name='logout_confirm'),

    path('logout/', CustomLogoutView.as_view(), name='logout'),

    path('set-cookie/', views.set_cookie, name='set_cookie'),
    path('get-cookie/', views.get_cookie, name='get_cookie'),

    path('set-session/', views.set_session, name='set_session'),
    path('get-session/', views.get_session, name='get_session'),
]
