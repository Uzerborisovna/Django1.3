# -*- coding: utf-8 -*-
import csv
import os
import sys

# Настраиваем Django
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'main.settings')

import django
django.setup()

from phones.models import Phone
from django.utils.text import slugify

# Удаляем старые телефоны
Phone.objects.all().delete()

# Читаем CSV и загружаем
with open('phones.csv', 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f, delimiter=';')
    count = 0
    for row in reader:
        phone = Phone(
            id=int(row['id']),
            name=row['name'],
            price=float(row['price']),
            image=row['image'],
            release_date=row['release_date'],
            lte_exists=row['lte_exists'].lower() == 'true'
        )
        phone.slug = slugify(row['name'])
        phone.save()
        count += 1
        print(f'✅ {count}. {phone.name} -> {phone.slug}')

print(f'\n🎉 Всего загружено: {Phone.objects.count()} телефонов')