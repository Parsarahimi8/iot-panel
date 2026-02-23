import pytest
from rest_framework.test import APIClient

from ..models import Customer, Device, TelemetryData


@pytest.fixture()
def api_client():
    return APIClient()


@pytest.fixture()
def customer(db):
    return Customer.objects.create(name="Acme", email="acme@example.com")


@pytest.fixture()
def device(customer, db):
    return Device.objects.create(
        serial_number="SN-0001",
        name="Device 1",
        device_type="sensor",  # مطابق choices خودت
        customer=customer,
        is_active=True,
    )


@pytest.fixture()
def telemetry(device, db):
    return TelemetryData.objects.create(
        device=device,
        metric_name="temperature",
        metric_value=25.5,
    )