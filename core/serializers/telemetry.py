# core/serializers.py  — جایگزین کامل بخش مربوط به telemetry
from rest_framework import serializers
from ..models import TelemetryData


class TelemetryCreateSerializer(serializers.ModelSerializer):
    """
    برای ارسال تلِمتری: device از URL تزریق می‌شود (serializer نباید device_id لازم بداند).
    فقط metric_name و metric_value ورودی‌اند؛ id و timestamp readonly هستند.
    """
    class Meta:
        model = TelemetryData
        fields = ["id", "timestamp", "metric_name", "metric_value"]
        read_only_fields = ["id", "timestamp"]

    def validate_metric_name(self, value: str) -> str:
        value = value.strip()
        if not value:
            raise serializers.ValidationError("metric_name cannot be empty.")
        if len(value) > 100:
            raise serializers.ValidationError("metric_name is too long.")
        return value


class TelemetryReadSerializer(serializers.ModelSerializer):
    """
    Serializer خواندنی برای لیست/نمایش تلِمتری — بدون device (در صورت نیاز می‌توان device را اضافه کرد).
    """
    class Meta:
        model = TelemetryData
        fields = ["id", "timestamp", "metric_name", "metric_value"]