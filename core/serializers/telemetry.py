from rest_framework import serializers
from core.models import TelemetryData, Device


class TelemetryCreateSerializer(serializers.ModelSerializer):
    device_id = serializers.PrimaryKeyRelatedField(
        source="device",
        queryset=Device.objects.all(),
        write_only=True,
    )

    class Meta:
        model = TelemetryData
        fields = ["id", "device_id", "timestamp", "metric_name", "metric_value"]
        read_only_fields = ["id", "timestamp"]

    def validate_metric_name(self, value: str) -> str:
        value = value.strip()
        if not value:
            raise serializers.ValidationError("metric_name cannot be empty.")
        if len(value) > 100:
            raise serializers.ValidationError("metric_name is too long.")
        return value


class TelemetryReadSerializer(serializers.ModelSerializer):
    class Meta:
        model = TelemetryData
        fields = ["id", "timestamp", "metric_name", "metric_value"]

