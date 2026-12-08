import random
import string

def generate_email():
    # Формат по заданию: имя_фамилия_номеркогорты_3цифры@домен
    return f"test_testov_59_{random.randint(100, 999)}@yandex.ru"

def generate_password(length=8):
    # Генерация случайного пароля (минимум 6 символов)
    chars = string.ascii_letters + string.digits
    return ''.join(random.choice(chars) for _ in range(length))