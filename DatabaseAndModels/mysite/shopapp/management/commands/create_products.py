from django.core.management.base import BaseCommand
from shopapp.models import Product


class Command(BaseCommand):
    help = "Создание продуктов для тестирования"

    def handle(self, *args, **options):
        self.stdout.write("Создание продуктов...")

        products_data = [
            {
                'name': 'Ноутбук',
                'description': 'Мощный ноутбук для разработки',
                'price': 75000.00,
                'quantity': 10,
            },
            {
                'name': 'Мышь беспроводная',
                'description': 'Эргономичная беспроводная мышь',
                'price': 1500.00,
                'quantity': 50,
            },
            {
                'name': 'Клавиатура механическая',
                'description': 'Механическая клавиатура с подсветкой',
                'price': 5000.00,
                'quantity': 25,
            },
            {
                'name': 'Монитор 27"',
                'description': 'IPS монитор с разрешением 2K',
                'price': 25000.00,
                'quantity': 15,
            },
        ]

        for product_info in products_data:
            product, created = Product.objects.get_or_create(
                name=product_info['name'],
                defaults={
                    'description': product_info['description'],
                    'price': product_info['price'],
                    'quantity': product_info['quantity'],
                }
            )
            if created:
                self.stdout.write(
                    self.style.SUCCESS(f'Продукт "{product.name}" создан')
                )
            else:
                self.stdout.write(
                    self.style.WARNING(f'Продукт "{product.name}" уже существует')
                )

        self.stdout.write(self.style.SUCCESS('Продукты успешно созданы/обновлены'))
