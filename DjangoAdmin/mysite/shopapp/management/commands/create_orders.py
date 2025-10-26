from django.core.management.base import BaseCommand
from django.contrib.auth.models import User

from shopapp.models import Product, Order


class Command(BaseCommand):
    help = "Создание заказов для тестирования"

    def handle(self, *args, **options):
        self.stdout.write("Создание заказов...")

        # Получаем первого пользователя или создаем тестового
        user = User.objects.first()
        if not user:
            self.stdout.write(
                self.style.ERROR('Пользователь не найден. Создайте суперпользователя.')
            )
            return

        # Получаем продукты
        products = Product.objects.all()
        if not products.exists():
            self.stdout.write(
                self.style.ERROR('Продукты не найдены. Сначала выполните create_products.')
            )
            return

        orders_data = [
            {
                'delivery_address': 'Москва, ул. Ленина, д. 10, кв. 5',
                'promocode': 'SALE2024',
                'user': user,
                'products_count': 2,
            },
            {
                'delivery_address': 'Санкт-Петербург, Невский проспект, д. 25',
                'promocode': '',
                'user': user,
                'products_count': 3,
            },
        ]

        for idx, order_info in enumerate(orders_data, start=1):
            order, created = Order.objects.get_or_create(
                user=order_info['user'],
                delivery_address=order_info['delivery_address'],
                defaults={
                    'promocode': order_info['promocode'],
                }
            )

            if created:
                # Добавляем продукты к заказу
                products_to_add = list(products[:order_info['products_count']])
                order.products.set(products_to_add)

                self.stdout.write(
                    self.style.SUCCESS(
                        f'Заказ #{order.pk} создан с {len(products_to_add)} продуктами'
                    )
                )
            else:
                self.stdout.write(
                    self.style.WARNING(f'Заказ #{order.pk} уже существует')
                )

        self.stdout.write(self.style.SUCCESS('Заказы успешно созданы'))
