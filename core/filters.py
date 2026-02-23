from django_filters import rest_framework as filters
from core.models import Device


class DeviceFilter(filters.FilterSet):
    customer_id = filters.NumberFilter(field_name="customer_id")
    device_type = filters.CharFilter(field_name="device_type")
    is_active = filters.BooleanFilter(field_name="is_active")

    class Meta:
        model = Device
        fields = ["customer_id", "device_type", "is_active"]