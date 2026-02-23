from django.db import models


class Customer(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} <{self.email}>"

    class Meta:
        ordering = ["-created_at"]

class Device(models.Model):

    class DeviceType(models.TextChoices):
        SENSOR = "sensor", "Sensor"
        GATEWAY = "gateway", "Gateway"
        ACTUATOR = "actuator", "Actuator"

    customer = models.ForeignKey(
        Customer,
        on_delete=models.CASCADE,
        related_name="devices"
    )

    serial_number = models.CharField(max_length=50, unique=True)
    name = models.CharField(max_length=255)

    device_type = models.CharField(
        max_length=20,
        choices=DeviceType.choices
    )

    is_active = models.BooleanField(default=True)

    last_seen = models.DateTimeField(
        null=True,
        blank=True
    )

    def __str__(self):
        return f"{self.serial_number} ({self.device_type})"

    class Meta:
        ordering = ["-id"]

class TelemetryData(models.Model):
    device = models.ForeignKey(
        Device,
        on_delete=models.CASCADE,
        related_name="telemetries"
    )

    timestamp = models.DateTimeField(auto_now_add=True)

    metric_name = models.CharField(max_length=100)

    metric_value = models.FloatField()

    def __str__(self):
        return f"{self.device.serial_number} - {self.metric_name}: {self.metric_value}"

    class Meta:
        ordering = ["-timestamp"]
        indexes = [
            models.Index(fields=["timestamp"]),
            models.Index(fields=["metric_name"]),
        ]

