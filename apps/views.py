from django.shortcuts import render

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, generics, filters
from .models import Author, Book, Article, Product
from .paginations import CustomArticlePagination
from .serializers import AuthorSerializer, BookSerializer, ArticleSerializer, ProductSerializer

from rest_framework.generics import ListAPIView
from django_filters.rest_framework import DjangoFilterBackend
from .filters import ProductFilter

class BookListCreateAPIView(APIView):
    def get(self, request):
        books = Book.objects.all()
        serializer = BookSerializer(books, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = BookSerializer(data=request.data)
        if serializer.is_valid():
            book = serializer.save()
            return Response(BookSerializer(book).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class AuthorListAPIView(APIView):
    def get(self, request):
        authors = Author.objects.prefetch_related('books').all()
        serializer = AuthorSerializer(authors, many=True)
        return Response(serializer.data)


class ArticleListView(ListAPIView):
    queryset = Article.objects.all().order_by('-created_at')  # kamayish tartibida
    serializer_class = ArticleSerializer
    pagination_class = CustomArticlePagination

class ProductListView(generics.ListAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = ProductFilter

    search_fields = ['name', 'category__name']   # name va category bo‘yicha qidiruv
    ordering_fields = ['price', 'stock', 'created_at']  # qaysi maydonlarga tartib berish mumkin
    ordering = ['created_at']  # default tartib