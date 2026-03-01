from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('all/', views.all_news, name='all_news'),
    path('news/<int:pk>/', views.read_news, name='read_news'),
    path('search/', views.search, name='search'),
    path('category/<int:pk>/', views.news_by_category, name='news_by_category'),
]