"""
forms.py

Форма для обновления профиля пользователя, включая поле для загрузки аватара.
"""

from django import forms
from .models import Profile

class ProfileForm(forms.ModelForm):
    """
    Форма для изменения профиля пользователя, включая аватар.
    """
    class Meta:
        model = Profile
        fields = ['bio', 'agreement_accepted', 'avatar']
