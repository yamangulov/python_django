"""
views.py

Файл содержит все представления для приложения myauth.

Старый функционал:
- Работа с куки и сессиями,
- Регистрация и аутентификация пользователей.

Новый функционал:
- Отображение страницы about-me с аватаром,
- Список пользователей,
- Детали профиля пользователя,
- Обновление профиля с аватаром.

Включены проверки прав доступа к изменению профилей.
"""

from django.contrib.auth.decorators import login_required, permission_required, user_passes_test
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.contrib.auth.views import LogoutView
from django.http import HttpRequest, HttpResponse, JsonResponse, HttpResponseForbidden
from django.contrib.auth import authenticate, login
from django.urls import reverse_lazy
from django.views import View
from django.views.generic import TemplateView, CreateView, ListView, DetailView, UpdateView
from django.utils.decorators import method_decorator

from .models import Profile
from .forms import ProfileForm


@method_decorator(login_required, name='dispatch')
class AboutMeView(TemplateView):
    """
    Страница "Обо мне" для текущего пользователя.
    Отображает профиль с аватаром.
    """
    template_name = "myauth/about-me.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        profile = Profile.objects.get(user=self.request.user)
        context['profile'] = profile
        return context


class RegisterView(CreateView):
    """
    Регистрация нового пользователя с автоматическим созданием профиля.
    В случае ошибок отображает их на странице.
    """
    form_class = UserCreationForm
    template_name = "myauth/register.html"
    success_url = reverse_lazy("myauth:about-me")

    def form_valid(self, form):
        response = super().form_valid(form)
        Profile.objects.create(user=self.object)
        username = form.cleaned_data.get("username")
        password = form.cleaned_data.get("password1")
        user = authenticate(
            self.request,
            username=username,
            password=password,
        )
        if user is not None:
            login(request=self.request, user=user)
        return response

    def form_invalid(self, form):
        # Можно добавить логирование ошибок
        print("Registration errors:", form.errors)
        return super().form_invalid(form)


class MyLogoutView(LogoutView):
    """
    Выход пользователя из системы.
    """
    next_page = reverse_lazy("myauth:login")


@user_passes_test(lambda u: u.is_superuser)
def set_cookie_view(request: HttpRequest) -> HttpResponse:
    """
    Установка cookie "fizz" со значением "buzz".
    Только для суперпользователя.
    """
    response = HttpResponse("Cookie set")
    response.set_cookie("fizz", "buzz", max_age=3600)
    return response


def get_cookie_view(request: HttpRequest) -> HttpResponse:
    """
    Получение значения cookie "fizz".
    """
    value = request.COOKIES.get("fizz", "default value")
    return HttpResponse(f"Cookie value: {value!r}")


@permission_required("myauth.view_profile", raise_exception=True)
def set_session_view(request: HttpRequest) -> HttpResponse:
    """
    Установка значения сессии "foobar".
    Требуется право просмотра профиля.
    """
    request.session["foobar"] = "spameggs"
    return HttpResponse("Session set!")


@login_required
def get_session_view(request: HttpRequest) -> HttpResponse:
    """
    Получение значения сессии "foobar".
    """
    value = request.session.get("foobar", "default")
    return HttpResponse(f"Session value: {value!r}")


class FooBarView(View):
    """
    Пример возврата JSON.
    """
    def get(self, request: HttpRequest) -> JsonResponse:
        return JsonResponse({"foo": "bar", "spam": "eggs"})


@method_decorator(login_required, name='dispatch')
class UserListView(ListView):
    """
    Список всех пользователей.
    """
    model = User
    template_name = "myauth/user_list.html"
    context_object_name = "users"


@method_decorator(login_required, name='dispatch')
class UserProfileDetailView(DetailView):
    """
    Детали профиля пользователя.
    Показывает всю информацию, включая аватар.
    """
    model = User
    template_name = "myauth/user_profile_detail.html"
    context_object_name = "user_obj"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        profile = Profile.objects.get(user=self.object)
        context['profile'] = profile
        user = self.request.user
        can_edit = user.is_staff or user == self.object
        context['can_edit'] = can_edit
        return context


@method_decorator(login_required, name='dispatch')
class UserProfileUpdateView(UpdateView):
    """
    Обновление профиля пользователя с проверкой прав.
    Пользователь может редактировать только свой профиль либо как is_staff.
    """
    model = Profile
    form_class = ProfileForm
    template_name = "myauth/user_profile_update.html"

    def dispatch(self, request, *args, **kwargs):
        profile = self.get_object()
        user = request.user
        if not (user.is_staff or profile.user == user):
            return HttpResponseForbidden("You do not have permission to edit this profile.")
        return super().dispatch(request, *args, **kwargs)

    def get_success_url(self):
        return reverse_lazy('myauth:user-profile', kwargs={'pk': self.object.user.pk})
