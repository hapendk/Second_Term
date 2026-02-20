from django.urls import path
from . import views
# указываем пространство имен, чтобы не было конфликтов ссылок
app_name = 'catalog'
urlpatterns = [
    path('', views.home_page, name='home'),
    path('products/', views.product_list, name='product_list'),
]
