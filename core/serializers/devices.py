from rest_framework import serializers
from core.models import Device, Customer


class DeviceSerializer(serializers.ModelSerializer):
    # ورودی مطابق تسک: device به یک customer وصل است
    customer_id = serializers.PrimaryKeyRelatedField(
        source="customer",
        queryset=Customer.objects.all(),
        write_only=True,
    )

    # خروجی: customer_id را هم بده که کلاینت راحت باشد
    customer = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = Device
        fields = [
            "id",
            "serial_number",
            "name",
            "device_type",
            "is_active",
            "last_seen",
            "customer_id",
            "customer",
        ]
        read_only_fields = ["id", "last_seen", "customer"]

    def get_customer(self, obj):
        # خروجی تمیز و senior-like (حداقل اطلاعات مفید)
        return {"id": obj.customer_id, "name": obj.customer.name, "email": obj.customer.email}

    def validate_serial_number(self, value: str) -> str:
        value = value.strip()
        if len(value) < 3:
            raise serializers.ValidationError("serial_number must be at least 3 characters.")
        return value

    def validate_name(self, value: str) -> str:
        value = value.strip()
        if not value:
            raise serializers.ValidationError("name cannot be empty.")
        return value


