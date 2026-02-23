from rest_framework import generics
from rest_framework.permissions import AllowAny
from drf_spectacular.utils import extend_schema

from core.models import Customer
from core.serializers import CustomerSerializer
from core.schema import EXAMPLE_CUSTOMER_CREATE


class CustomersListCreateView(generics.ListCreateAPIView):
    """
    Part 2 endpoints (exact):
      - GET  /api/customers/
      - POST /api/customers/
    """
    queryset = Customer.objects.all().order_by("-created_at")
    serializer_class = CustomerSerializer
    permission_classes = [AllowAny]  # فعلاً آزاد؛ Part 8 می‌بندیم

    @extend_schema(
        summary="List all customers",
        description="Returns a paginated list of customers.",
        tags=["Customers"],
    )
    def get(self, request, *args, **kwargs):
        return super().get(request, *args, **kwargs)

    @extend_schema(
        summary="Create a new customer",
        description="Creates a customer. Email must be unique.",
        tags=["Customers"],
        examples=[EXAMPLE_CUSTOMER_CREATE],
    )
    def post(self, request, *args, **kwargs):
        return super().post(request, *args, **kwargs)