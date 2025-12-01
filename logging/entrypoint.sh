#!/bin/bash

# Ожидание готовности базы данных (если используется PostgreSQL или MySQL, но здесь SQLite, так что не нужно)

# Запуск миграций
python manage.py migrate

# Создание суперпользователя и тестовых пользователей (если не существует)
echo "from django.contrib.auth import get_user_model; User = get_user_model(); User.objects.filter(username='admin').exists() or User.objects.create_superuser('admin', 'admin@example.com', 'admin'); User.objects.filter(username='user1').exists() or User.objects.create_user('user1', 'user1@example.com', 'password123'); User.objects.filter(username='user2').exists() or User.objects.create_user('user2', 'user2@example.com', 'password123'); User.objects.filter(username='user3').exists() or User.objects.create_user('user3', 'user3@example.com', 'password123')" | python manage.py shell

# Загрузка фикстур


# Запуск приложения
exec "$@"
