import django_filters
from django.db.models import Count
from .models import Product

class ProductFilter(django_filters.FilterSet):
    price_min = django_filters.NumberFilter(field_name='price', lookup_expr='gte')
    price_max = django_filters.NumberFilter(field_name='price', lookup_expr='lte')
    stock__gte = django_filters.NumberFilter(field_name='stock', lookup_expr='gte')
    category_count = django_filters.NumberFilter(method='filter_category_count')

    class Meta:
        model = Product
        fields = ['price_min', 'price_max', 'stock__gte', 'category_count']

    def filter_category_count(self, queryset, name, value):
        return queryset.annotate(cat_count=Count('category')).filter(cat_count=value)
