from django.conf.urls.static import static
from django.urls import path

from . import views
from .views import upload_file
from django.conf import settings

app_name = 'shopapp'

urlpatterns = [
    path('', views.shop_index, name='index'),
    path('products/', views.products_list, name='products-list'),
    path('orders/', views.orders_list, name='orders-list'),
    path('upload/', upload_file, name='upload_file'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
