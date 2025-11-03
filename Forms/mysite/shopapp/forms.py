from django import forms
from .models import Product, Order

class ProductModelForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = [
            "name",
            "description",
            "price",
            "discount",
            "archived",
        ]

class OrderModelForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = [
            "delivery_address",
            "promocode",
            "products",
            # "user",  # Только если требуется явно выбирать пользователя
        ]
    products = forms.ModelMultipleChoiceField(
        queryset=Product.objects.all(),
        widget=forms.CheckboxSelectMultiple,
        required=True
    )