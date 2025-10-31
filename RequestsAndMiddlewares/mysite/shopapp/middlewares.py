import time
from django.http import JsonResponse

class ThrottleMiddleware:
    """
    Middleware для ограничения частоты запросов по IP.
    Ограничение: запрос не чаще, чем 1 раз в 5 секунд.
    """
    def __init__(self, get_response):
        self.get_response = get_response
        self.ip_cache = {}

    def __call__(self, request):
        # Получить IP пользователя
        ip = self.get_client_ip(request)
        now = time.time()

        # Проверка, был ли запрос с этого IP недавно
        last_request_time = self.ip_cache.get(ip)
        if last_request_time is not None and now - last_request_time < 5:
            return JsonResponse({'error': 'Слишком много запросов. Повторите попытку позже.'}, status=429)

        # Обновить время последнего запроса
        self.ip_cache[ip] = now

        response = self.get_response(request)
        return response

    def get_client_ip(self, request):
        # Попытка получить реальный IP через заголовок X-Forwarded-For (если nginx/прокси)
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0].strip()
        else:
            ip = request.META.get('REMOTE_ADDR')
        return ip
