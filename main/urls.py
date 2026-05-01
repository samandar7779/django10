from django.urls import path

from .views import home, news_detail,news_by_category, add_news, add_category, update_news, delete_news


urlpatterns = [
    path('', home, name='home'),
    path('new/<int:news_id>/', news_detail, name='detail'),
    path('news/add/', add_news, name='add_news'),
    path('new/<int:news_id>/delete/', delete_news, name='delete_news'),
    path('new/<int:news_id>/update/', update_news, name='update_news'),
    path('category/add/', add_category, name='add_category'),
    path('categories/<int:category_id>/', news_by_category, name='news_by_category'),

]