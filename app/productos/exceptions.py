from rest_framework.views import exception_handler
from rest_framework.response import Response
from rest_framework import status
from django.db import IntegrityError

def custom_exception_handler(exc, context):
    # Primero deja que DRF maneje lo básico
    response = exception_handler(exc, context)

    # Choques de unicidad -> 409
    if isinstance(exc, IntegrityError):
        return Response({
            "success": False,
            "error": {
                "type": "ConflictError",
                "detail": "El recurso ya existe o viola una restricción de unicidad."
            }
        }, status=status.HTTP_409_CONFLICT)

    if response is not None:
        response.data = {
            "success": False,
            "error": {
                "type": exc.__class__.__name__,
                "detail": response.data
            }
        }
    return response