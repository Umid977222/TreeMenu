from django.http import HttpResponse
from django.urls import path

urlpatterns = [
    path('', lambda r: HttpResponse('<h1>Главная</h1>')),
    path('about/', lambda r: HttpResponse('<h1>О нас</h1>')),
    path('about/team/', lambda r: HttpResponse('<h1>Команда</h1>')),
    path('contacts/', lambda r: HttpResponse('<h1>Контакты</h1>')),
]
