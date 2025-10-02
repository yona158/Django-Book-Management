from django.shortcuts import render
from rest_framework import viewsets
from .models import Author, Book, Category
from .serializers import AuthorSerializer, CategorySerializer, BookReadSerializer, BookWriteSerializer

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.decorators import action
from django.db.models import Q
from rest_framework.pagination import PageNumberPagination

class StandardResultsSetPagination(PageNumberPagination):
    page_size = 5
    page_size_query_param = 'page_size'
    max_page_size = 50


class AuthorViewSet(viewsets.ModelViewSet):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all()
    pagination_class = StandardResultsSetPagination

    def get_serializer_class(self):
        if self.action in ['list', 'retrieve']:  # for GET
            return BookReadSerializer
        return BookWriteSerializer  # for POST/PUT/PATCH

    
    @action(detail=False, methods=['get'], url_path='search')
    def search_books(self, request):
        keyword = request.query_params.get('q', '').strip()
        if not keyword:
            return Response({"detail": "No query provided."})
        
        books = self.queryset.filter(Q(title__icontains=keyword) | Q(description__icontains=keyword))
        page = self.paginate_queryset(books)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        
        serializer = self.get_serializer(books, many=True)
        return Response(serializer.data)


class BooksByAuthor(APIView):
    # return all books by author name
    def get(self,request,author_id):
        books=Book.objects.filter(author__id = author_id)
        serializer = BookReadSerializer(books ,many = True)
        return Response(serializer.data) 

class AuthorBooksNumber(APIView):
    # return the count of the author books
    def get(self,request):
        from django.db.models import Count
        data = Author.objects.annotate(total_books=Count('books')).values('name','total_books')
        return Response(data)


# class SearchForBooks(APIView):
#     # search about books by keywords
#     def get(self,request):
#         keyword = self.request.GET.get('q','')
#         books = Book.objects.filter(Q(title__icontains=keyword) | Q(description__icontains=keyword))
#         serializer = BookReadSerializer(books, many=True)
#         return Response(serializer.data)


