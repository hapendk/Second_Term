from django.shortcuts import render

# Create your views here.
MOCK_PRODUCTS = [
    {'name': 'Худи оверсайз', 'price': 3500, 'in_stock': True},
    {'name': 'Кроссовки', 'price': 5200, 'in_stock': True},
    {'name': 'Рюкзак городской', 'price': 2100, 'in_stock': False},
]
def home_page(request):
    # Функция render сама загружает шаблон и отдает HttpResponse
    return render(request, 'catalog/home.html')
def product_list(request):
    # упаковываем данные в словарь контекста
    context = {'products': MOCK_PRODUCTS}
    # передаем контекст третьим параметром
    return render(request, 'catalog/product_list.html', context)
