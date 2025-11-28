from django import forms

from .models import Product


class ProductForm(forms.ModelForm):
    """
    Форма для создания и редактирования товара.

    Используется для ввода основных полей товара и загрузки
    одного дополнительного изображения.
    """

    images = forms.ImageField(
        label="Дополнительное изображение",
        required=False,
        widget=forms.ClearableFileInput(),
        help_text="Загрузите дополнительное изображение товара (необязательно).",
    )

    class Meta:
        """
        Метаданные формы товара.

        Определяет, какие поля модели Product используются в форме.
        """

        model = Product
        fields = ("name", "price", "description", "discount", "preview")

