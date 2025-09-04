from rest_framework.pagination import PageNumberPagination

class QueryPagination(PageNumberPagination):
    page_query_param = 'page'
    page_size_query_param = 'limit'  # permite ?limit=10
    max_page_size = 100

    def get_paginated_response_dict(self, data):
        return {
            "success": True,
            "data": data,
            "meta": {
                "count": self.page.paginator.count,
                "next": self.get_next_link(),
                "previous": self.get_previous_link(),
                "page": int(self.request.query_params.get(self.page_query_param, 1)),
                "limit": int(self.request.query_params.get(self.page_size_query_param, self.page_size)),
            }
        }