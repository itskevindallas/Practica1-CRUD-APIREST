from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.request import Request
from django.db.models import QuerySet
from django.db import IntegrityError
from .models import Producto
from .serializers import ProductoSerializer
from .pagination import QueryPagination

class ProductoViewSet(viewsets.ModelViewSet):
    queryset: QuerySet = Producto.objects.all()
    serializer_class = ProductoSerializer
    pagination_class = QueryPagination
    ordering_fields = ['precio', 'nombre', 'creado_en', 'id']

    def _apply_custom_sort(self, request: Request, qs: QuerySet) -> QuerySet:
        sort = request.query_params.get('sort')  # formato: campo,desc|asc
        if sort:
            parts = sort.split(',')
            campo = parts[0].strip()
            sentido = parts[1].strip().lower() if len(parts) > 1 else 'asc'
            if campo in self.ordering_fields:
                if sentido == 'desc':
                    campo = f'-{campo}'
                return qs.order_by(campo)
        return qs

    def list(self, request: Request, *args, **kwargs):
        qs = self._apply_custom_sort(request, self.get_queryset())
        page = self.paginate_queryset(qs)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            # respuesta paginada estandarizada
            payload = self.paginator.get_paginated_response_dict(serializer.data)
            return Response(payload)
        serializer = self.get_serializer(qs, many=True)
        return Response({"success": True, "data": serializer.data})

    def retrieve(self, request: Request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance)
        return Response({"success": True, "data": serializer.data})

    def create(self, request: Request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            self.perform_create(serializer)
        except IntegrityError:
            # nombre único -> 409
            return Response({
                "success": False,
                "error": {"type": "ConflictError", "detail": "Ya existe un producto con ese nombre."}
            }, status=status.HTTP_409_CONFLICT)
        headers = self.get_success_headers(serializer.data)
        return Response({"success": True, "data": serializer.data}, status=status.HTTP_201_CREATED, headers=headers)

    def update(self, request: Request, *args, **kwargs):
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        try:
            self.perform_update(serializer)
        except IntegrityError:
            return Response({
                "success": False,
                "error": {"type": "ConflictError", "detail": "Ya existe un producto con ese nombre."}
            }, status=status.HTTP_409_CONFLICT)
        return Response({"success": True, "data": serializer.data})

    def destroy(self, request: Request, *args, **kwargs):
        instance = self.get_object()
        self.perform_destroy(instance)
        return Response({"success": True, "data": None}, status=status.HTTP_204_NO_CONTENT)