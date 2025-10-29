from django.shortcuts import render
from django.http import HttpRequest, HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt

from .models import Product, Order

MAX_FILE_SIZE = 1 * 1024 * 1024  # 1 Мб в байтах

@csrf_exempt
def upload_file(request):
    if request.method == 'POST':
        upload = request.FILES.get('file')
        if not upload:
            return render(request, 'shopapp/upload_form.html', {'error': 'Файл не передан'})
        if upload.size > MAX_FILE_SIZE:
            return render(request, 'shopapp/upload_form.html', {'error': 'Файл слишком большой (макс. 1 Мб)'})

        with open(f'media/uploads/{upload.name}', 'wb+') as destination:
            for chunk in upload.chunks():
                destination.write(chunk)

        return render(request, 'shopapp/upload_form.html', {'message': 'Файл успешно загружен'})

    # GET — показать форму
    return render(request, 'shopapp/upload_form.html')

def shop_index(request: HttpRequest) -> HttpResponse:
    """Главная страница магазина со списком доступных страниц"""
    context = {
        'pages': [
            {'name': 'Список продуктов', 'url': '/shop/products/'},
            {'name': 'Список заказов', 'url': '/shop/orders/'},
        ]
    }
    return render(request, 'shopapp/shop_index.html', context)


def products_list(request: HttpRequest) -> HttpResponse:
    """Список всех продуктов"""
    products = Product.objects.filter(archived=False).order_by('name')
    context = {
        'products': products,
    }
    return render(request, 'shopapp/products_list.html', context)


def orders_list(request: HttpRequest) -> HttpResponse:
    """Список всех заказов с загруженными пользователями и продуктами"""
    orders = Order.objects.select_related('user').prefetch_related('products').all()
    context = {
        'orders': orders,
    }
    return render(request, 'shopapp/orders_list.html', context)
