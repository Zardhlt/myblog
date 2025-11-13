from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('article_list/', views.article_list, name='article_list'),
    path('article/<int:article_id>/', views.detail, name='detail'),
    path('create_article/', views.create_article, name='create_article'),
    path('article_detail/<int:pk>/', views.article_detail, name='article_detail'),
    path('article/<int:pk>/edit/', views.edit_article, name='edit_article'),
    path('article/<int:pk>/delete/', views.delete_article, name='delete_article'),
]