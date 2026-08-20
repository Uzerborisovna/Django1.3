import csv
import os

# Говорим Django, где лежат его настройки
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'work_with_database.settings')

# Импортируем Django и настраиваем его
import django
django.setup()

# Теперь импортируем нашу модель
from phones.models import Phone

print("Начинаю импорт...")

# Удаляем старые телефоны (чтобы не было дублей)
Phone.objects.all().delete()

# Открываем и читаем CSV файл
with open('phones.csv', 'r', encoding='utf-8') as file:
    reader = csv.DictReader(file, delimiter=';')
    count = 0
    for row in reader:
        # Создаем телефон
        phone = Phone(
            id=int(row['id']),
            name=row['name'],
            price=float(row['price']),
            image=row['image'],
            release_date=row['release_date'],
            lte_exists=row['lte_exists'].lower() == 'true'
        )
        phone.save()
        count += 1
        print(f'Добавлен: {phone.name}')

print(f'Импорт завершен. Всего загружено: {count} телефонов')