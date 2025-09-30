from rest_framework import serializers
from .models import Author, Book, Article, Product
from datetime import date


class BookSerializer(serializers.ModelSerializer):
    author = serializers.CharField()

    class Meta:
        model = Book
        fields = ['title', 'author', 'price', 'published_date']

    def validate_published_date(self, value):
        if value > date.today():
            raise serializers.ValidationError("published_date kelajakda bo'lishi mumkin emas.")
        return value

    def create(self, validated_data):
        author_name = validated_data.pop('author')
        author, created = Author.objects.get_or_create(name=author_name)
        return Book.objects.create(author=author, **validated_data)


class AuthorSerializer(serializers.ModelSerializer):
    books = BookSerializer(many=True, read_only=True)

    class Meta:
        model = Author
        fields = ['name', 'birth_date', 'books']


class ArticleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Article
        fields = ['id', 'title', 'content', 'views', 'created_at']

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ['id', 'name', 'price', 'category', 'stock', 'created_at']