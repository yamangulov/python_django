"""
Формы для приложения shopapp.

ProductForm:
- Форма для создания/редактирования модели Product через Django-admin или CBV.
- Дополнительное поле images предназначалось для массовой загрузки, но в стандартном Django ClearableFileInput не поддерживает multiple uploads.
"""

from django import forms

from .models import Product

class ProductForm(forms.ModelForm):
    """
    Форма для создания и редактирования продуктов.

    Поле images создается для загрузки изображения, но без опции multiple.
    Если требуется массовая загрузка изображений — реализовать через обычные поля
    и/или отдельные обработчики.
    """
    images = forms.ImageField(
        required=False,
        widget=forms.ClearableFileInput(),  # multiple не поддерживается стандартным виджетом
    )

    class Meta:
        model = Product
        fields = ("name", "price", "description", "discount", "preview")
