from django.urls import path
from .views import BookListCreateAPIView, AuthorListAPIView, ArticleListView

urlpatterns = [
    path('books/', BookListCreateAPIView.as_view(), name='book-list-create'),
    path('authors/', AuthorListAPIView.as_view(), name='author-list'),
    path('articles/', ArticleListView.as_view(), name='article-list'),
]
