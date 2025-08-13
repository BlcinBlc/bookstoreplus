from django.shortcuts import render, get_object_or_404
from .models import Genre, Book

def index(request):
    genres = Genre.objects.all().prefetch_related('books')
    books = Book.objects.select_related('genre').all()
    return render(request, 'store/index.html', {'genres': genres, 'books': books})

def genre_books(request, genre_id):
    genres = Genre.objects.all()
    genre = get_object_or_404(Genre, id=genre_id)
    books = Book.objects.filter(genre=genre)
    return render(request, 'store/index.html', {
        'genres': genres,
        'books': books,
        'selected_genre': genre
    })



def book_detail(request, pk):
    book = get_object_or_404(Book.objects.select_related('genre'), pk=pk)
    genres = Genre.objects.all()
    return render(request, 'store/book_detail.html', {
        'book': book,
        'genres': genres
    })