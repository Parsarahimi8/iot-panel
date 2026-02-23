from rest_framework import generics
from rest_framework.permissions import AllowAny
from drf_spectacular.utils import extend_schema

from ..models import Customer
from ..serializers import CustomerSerializer
from ..schema import EXAMPLE_CUSTOMER_CREATE


class CustomersListCreateView(generics.ListCreateAPIView):
    """
    Part 2 endpoints (exact):
      - GET  /api/customers/
      - POST /api/customers/
    """
    queryset = Customer.objects.all().order_by("-created_at")
    serializer_class = CustomerSerializer
    permission_classes = [AllowAny]  # فعلاً آزاد؛ Part 8 می‌بندیم

    @extend_schema(tags=["Customers"], summary="List/Create customers")
    def get(self, request, *args, **kwargs):
        return super().get(request, *args, **kwargs)

    @extend_schema(tags=["Customers"], summary="List/Create customers")
    def post(self, request, *args, **kwargs):
        return super().post(request, *args, **kwargs)