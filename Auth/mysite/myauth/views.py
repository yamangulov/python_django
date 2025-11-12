"""
Views для приложения myauth

Содержит views для установки и чтения cookies и сессий,
а также класс представления для страницы подтверждения выхода.
"""

from django.http import HttpResponse
from django.views.generic import TemplateView


def set_cookie(request):
    """
    Установить cookie 'mycookie' со значением 'cookie_value'.
    """
    response = HttpResponse("Cookie 'mycookie' has been установлен.")
    response.set_cookie('mycookie', 'cookie_value')
    return response


def get_cookie(request):
    """
    Получить значение cookie 'mycookie',
    если отсутствует - вернуть значение по умолчанию.
    """
    value = request.COOKIES.get('mycookie', 'Cookie не найдена')
    return HttpResponse(f'Значение cookie: {value}')


def set_session(request):
    """
    Установить в сессию переменную 'mysession' со значением 'session_value'.
    """
    request.session['mysession'] = 'session_value'
    return HttpResponse("Сессионная переменная 'mysession' установлена.")


def get_session(request):
    """
    Получить значение сессионной переменной 'mysession',
    если отсутствует - вернуть значение по умолчанию.
    """
    value = request.session.get('mysession', 'Сессионная переменная не найдена')
    return HttpResponse(f'Значение сессии: {value}')


class LogoutConfirmView(TemplateView):
    """
    Отображает страницу подтверждения выхода с кнопкой.

    По нажатию кнопки POST-запрос отправляется на view logout для выхода.
    """
    template_name = 'myauth/logout_confirm.html'
