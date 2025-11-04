"""
URL patterns for mainapp: main page + send_images API
"""
from django.urls import path
from .views import main_page, send_images

urlpatterns = [
    path('', main_page, name='main-page'),
    path('send_images/', send_images, name='send-images'),
]
