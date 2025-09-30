from django.contrib import admin
from .models import Author, Book, Article, Order


@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'birth_date')
    search_fields = ('name',)
    ordering = ('name',)


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'author', 'price', 'published_date')
    list_filter = ('author', 'published_date')
    search_fields = ('title', 'author__name')
    ordering = ('-published_date',)


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'views', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('title', 'content')
    ordering = ('-created_at',)
    readonly_fields = ('views', 'created_at')

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'product', 'user', 'quantity', 'status', 'ordered_at')
    list_filter = ('status', 'ordered_at')
    readonly_fields = ('ordered_at',)