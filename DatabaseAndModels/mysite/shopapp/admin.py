from django.contrib import admin
from .models import Product, Order


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'quantity', 'archived', 'created_at')
    list_filter = ('archived', 'created_at')
    search_fields = ('name', 'description')
    ordering = ('name',)


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'delivery_address', 'promocode', 'created_at')
    list_filter = ('created_at', 'user')
    search_fields = ('delivery_address', 'promocode', 'user__username')
    filter_horizontal = ('products',)
    ordering = ('-created_at',)
