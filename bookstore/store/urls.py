from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='home'),
 path('genre/<int:genre_id>/', views.genre_books, name='genre_books'),
    path('book/<int:pk>/', views.book_detail, name='book_detail'),

]
