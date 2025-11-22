"""
Сериализаторы для моделей Product и Order приложения shopapp.

Используют ModelSerializer для упрощенного преобразования ORM-объектов
в формат, пригодный для работы в Django REST Framework (JSON/XML и др).
"""

from rest_framework import serializers
from .models import Product, Order, ProductImage


class ProductImageSerializer(serializers.ModelSerializer):
    """
    Сериализатор для изображений продуктов.

    Отдельно используется в ProductSerializer для вложенного представления изображений.
    """
    class Meta:
        model = ProductImage
        fields = [
            "id",
            "image",
            "description",
        ]


class ProductSerializer(serializers.ModelSerializer):
    """
    Сериализатор для модели Product.

    Включает все поля продукта, отображает связанные изображения как вложенный список.
    """
    images = ProductImageSerializer(many=True, read_only=True)

    class Meta:
        model = Product
        fields = [
            "id",
            "name",
            "description",
            "price",
            "discount",
            "created_at",
            "archived",
            "preview",
            "images",
        ]


class OrderSerializer(serializers.ModelSerializer):
    """
    Сериализатор для модели Order.

    Включает все поля заказа и отображает набор product id.

    Поле user является HiddenField, автоматически назначается текущим аутентифицированным пользователем.
    """
    products = serializers.PrimaryKeyRelatedField(queryset=Product.objects.all(), many=True)
    user = serializers.HiddenField(default=serializers.CurrentUserDefault())

    class Meta:
        model = Order
        fields = [
            "id",
            "delivery_address",
            "promocode",
            "created_at",
            "user",
            "products",
            "receipt",
        ]
        read_only_fields = ["created_at"]
