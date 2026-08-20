from django.shortcuts import render, redirect, get_object_or_404
from .models import Phone


def index(request):
    return redirect('catalog')


def show_catalog(request):
    # Получаем параметр сортировки из URL
    sort = request.GET.get('sort', 'name')

    # Разрешаем только безопасные варианты сортировки
    allowed_sorts = ['name', '-name', 'price', '-price']
    if sort not in allowed_sorts:
        sort = 'name'

    # Получаем все телефоны с сортировкой
    phones = Phone.objects.all().order_by(sort)

    template = 'catalog.html'
    context = {
        'phones': phones,
    }
    return render(request, template, context)


def show_product(request, slug):
    # Находим телефон по slug или возвращаем 404
    phone = get_object_or_404(Phone, slug=slug)

    template = 'product.html'
    context = {
        'phone': phone,
    }
    return render(request, template, context)
