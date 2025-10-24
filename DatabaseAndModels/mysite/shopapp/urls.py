from django.urls import path
from . import views

app_name = 'shopapp'

urlpatterns = [
    path('', views.shop_index, name='index'),
    path('products/', views.products_list, name='products-list'),
    path('orders/', views.orders_list, name='orders-list'),
]
