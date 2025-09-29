from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('api/shorten/', views.shorten_url, name='shorten_url'),
    path('<str:short_code>/', views.redirect_url, name='redirect_url'),
]
