from rest_framework import generics
from rest_framework.permissions import AllowAny
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import OrderingFilter
from drf_spectacular.utils import extend_schema

from ..models import Device
from ..serializers import DeviceSerializer
from ..filters import DeviceFilter
from ..schema import DEVICE_LIST_PARAMS, EXAMPLE_DEVICE_CREATE


class DevicesListCreateView(generics.ListCreateAPIView):
    """
    Exact endpoints (per task):
      - GET  /api/devices/   (list + filtering + pagination)
      - POST /api/devices/  (create)
    """
    queryset = Device.objects.select_related("customer").all().order_by("-id")
    serializer_class = DeviceSerializer
    permission_classes = [AllowAny]  # Part 8 می‌بندیم

    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_class = DeviceFilter
    ordering_fields = ["id", "serial_number", "device_type", "last_seen"]
    ordering = ["-id"]

    @extend_schema(
        summary="List all devices",
        description="Returns a paginated list of devices. Supports filtering via query params.",
        tags=["Devices"],
        parameters=DEVICE_LIST_PARAMS,
    )
    def get(self, request, *args, **kwargs):
        return super().get(request, *args, **kwargs)

    @extend_schema(
        summary="Register a new device",
        description="Registers a device under a customer. serial_number must be unique.",
        tags=["Devices"],
        examples=[EXAMPLE_DEVICE_CREATE],
    )
    def post(self, request, *args, **kwargs):
        return super().post(request, *args, **kwargs)


class DeviceDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    Exact endpoints (per task):
      - GET    /api/devices/{id}/
      - PATCH  /api/devices/{id}/
      - DELETE /api/devices/{id}/
    """
    queryset = Device.objects.select_related("customer").all()
    serializer_class = DeviceSerializer
    permission_classes = [AllowAny]  # Part 8 می‌بندیم

    lookup_field = "id"
    lookup_url_kwarg = "id"

    @extend_schema(
        summary="Retrieve device details",
        description="Returns a single device by id.",
        tags=["Devices"],
    )
    def get(self, request, *args, **kwargs):
        return super().get(request, *args, **kwargs)

    @extend_schema(
        summary="Update device information",
        description="Partially updates device fields (PATCH).",
        tags=["Devices"],
    )
    def patch(self, request, *args, **kwargs):
        return super().patch(request, *args, **kwargs)

    @extend_schema(
        summary="Delete a device",
        description="Deletes a device by id.",
        tags=["Devices"],
    )
    def delete(self, request, *args, **kwargs):
        return super().delete(request, *args, **kwargs)

