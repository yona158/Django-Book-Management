# library/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import BookViewSet, AuthorViewSet, CategoryViewSet, BooksByAuthor,AuthorBooksNumber,SearchForBooks

router = DefaultRouter()
router.register(r'books', BookViewSet)
router.register(r'authors', AuthorViewSet)
router.register(r'categories', CategoryViewSet)

urlpatterns = [
    path('', include(router.urls)), 
    path('books/author/<int:author_id>/', BooksByAuthor.as_view(), name='books-by-author'),
    path('books/count/', AuthorBooksNumber.as_view(), name='book-count'),
    path('books/search/', SearchForBooks.as_view(), name='search-books'),
]
