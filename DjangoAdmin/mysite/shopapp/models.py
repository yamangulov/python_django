from django.db import models
from django.contrib.auth.models import User

class Product(models.Model):
    """Модель продукта"""
    name = models.CharField(max_length=200, verbose_name="Название")
    description = models.TextField(blank=True, verbose_name="Описание")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена")
    discount = models.DecimalField(max_digits=5, decimal_places=2, default=0, verbose_name="Скидка")  # новое поле
    quantity = models.PositiveSmallIntegerField(default=0, verbose_name="Количество")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
    archived = models.BooleanField(default=False, verbose_name="Архивный")

    class Meta:
        ordering = ['name']
        verbose_name = 'Продукт'
        verbose_name_plural = 'Продукты'

    def __str__(self):
        return self.name

class Order(models.Model):
    """Модель заказа"""
    delivery_address = models.TextField(verbose_name="Адрес доставки")
    promocode = models.CharField(max_length=50, blank=True, verbose_name="Промокод")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='orders',
        verbose_name="Пользователь"
    )
    products = models.ManyToManyField(
        Product,
        related_name='orders',
        verbose_name="Продукты"
    )

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Заказ'
        verbose_name_plural = 'Заказы'

    def __str__(self):
        return f"Заказ #{self.pk} от {self.user.username}"
