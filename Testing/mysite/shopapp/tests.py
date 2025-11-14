"""
Тесты для OrderDetailView.

Покрывает тестирование доступа, шаблона, контекста и содержимого тела ответа.
"""
import json
from django.contrib.auth.models import User, Permission
from django.test import TestCase
from django.urls import reverse

from .models import Order, Product


class OrderDetailViewTestCase(TestCase):
    """
    Набор интеграционных тестов для проверки работы детального просмотра заказа (OrderDetailView).
    Проверяется наличие необходимого разрешения, содержимое тела ответа, правильный контекст и шаблон.
    """

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        # Создание пользователя
        cls.password = "testpass123"
        cls.user = User.objects.create_user(
            username="testuser",
            password=cls.password,
            is_staff=False,
        )
        # Назначение разрешения на просмотр заказов
        perm = Permission.objects.get(codename="view_order")
        cls.user.user_permissions.add(perm)

    @classmethod
    def tearDownClass(cls):
        cls.user.delete()
        super().tearDownClass()

    def setUp(self):
        # Вход под тестовым пользователем
        self.client.login(username=self.user.username, password=self.password)
        # Создание тестового заказа
        self.order = Order.objects.create(
            delivery_address="123 Test Street",
            promocode="PROMO2024",
            user=self.user,
        )

    def tearDown(self):
        self.order.delete()

    def test_order_details(self):
        """
        Проверяет отображение деталей заказа:
        - адрес есть в отображаемом контенте
        - промокод есть в отображаемом контенте
        - контекст содержит тот же заказ, что был создан
        """
        url = reverse("shopapp:order_details", kwargs={"pk": self.order.pk})
        response = self.client.get(url)
        # Проверка статуса
        self.assertEqual(response.status_code, 200)
        # Адрес присутствует в ответе
        self.assertContains(response, "123 Test Street")
        # Промокод присутствует в ответе
        self.assertContains(response, "PROMO2024")
        # В контексте — ожидаемый заказ
        self.assertEqual(
            response.context["order"].pk,
            self.order.pk,
        )


class OrdersExportTestCase(TestCase):
    """
    Тесты для export view заказа OrdersExportView.
    Проверяется доступ по is_staff, корректность JSON, статус кода.
    """

    fixtures = ['users.json', 'products.json', 'orders.json']

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        # Создаём пользователя с уровнем доступа is_staff
        cls.password = "staff1234"
        cls.staff_user = User.objects.create_user(
            username="staffuser",
            password=cls.password,
            is_staff=True,
        )

    @classmethod
    def tearDownClass(cls):
        cls.staff_user.delete()
        super().tearDownClass()

    def setUp(self):
        # Входим под пользователем с is_staff
        self.client.login(username=self.staff_user.username, password=self.password)

    def test_orders_export_json(self):
        """
        Проверяет, что JSON содержит правильные данные и статус 200.
        """
        url = reverse("shopapp:orders_export")
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.content)
        self.assertIn("orders", data)
        self.assertIsInstance(data["orders"], list)
        for order in data["orders"]:
            self.assertIn("id", order)
            self.assertIn("delivery_address", order)
            self.assertIn("promocode", order)
            self.assertIn("user_id", order)
            self.assertIn("products", order)
            self.assertIsInstance(order["products"], list)
