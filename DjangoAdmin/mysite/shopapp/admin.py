from django.contrib import admin
from .models import Product, Order

# Групповое действие для архивации
@admin.action(description="Архивировать выбранные продукты")
def archive_products(modeladmin, request, queryset):
    queryset.update(archived=True)

# Групповое действие для деархивации
@admin.action(description="Деархивировать выбранные продукты")
def unarchive_products(modeladmin, request, queryset):
    queryset.update(archived=False)

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        'id', 'name', 'description', 'price', 'discount', 'quantity', 'created_at', 'archived'
    )
    list_filter = ('archived', 'created_at')
    search_fields = ('name', 'description', 'price', 'discount', 'quantity')  # строковые и числовые поля для поиска
    ordering = ('name',)
    actions = [archive_products, unarchive_products]

    # Связь Order (отображение заказов для продукта)
    def get_orders(self, obj):
        return ", ".join([f"#{order.id}" for order in obj.orders.all()])
    get_orders.short_description = "Заказы"
    readonly_fields = ('get_orders',)

    # Группировка полей на странице деталей объекта
    fieldsets = (
        (None, {  # Базовая группа — без названия
            'fields': ('name', 'description'),
        }),
        ('Цены', {  # Группа по цене
            'fields': ('price', 'discount'),
        }),
        ('Связанные заказы', {  # Отображение связи "ко многим"
            'fields': ('get_orders',),
        }),
        ('Дополнительные опции', {  # Свёрнутая группа
            'fields': ('archived',),
            'classes': ('collapse',),
        }),
    )

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'delivery_address', 'promocode', 'created_at')
    list_filter = ('created_at', 'user')
    search_fields = ('delivery_address', 'promocode', 'user__username')
    filter_horizontal = ('products',)
    ordering = ('-created_at',)



