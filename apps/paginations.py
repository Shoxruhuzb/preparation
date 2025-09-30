from rest_framework.pagination import PageNumberPagination
from rest_framework.response import Response

class CustomArticlePagination(PageNumberPagination):
    page_size = 10
    max_page_size = 50
    page_size_query_param = 'page_size'

    def get_page_size(self, request):
        page_size = super().get_page_size(request)
        if page_size and page_size > self.max_page_size:
            return self.max_page_size
        return page_size
