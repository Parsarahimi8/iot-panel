import pytest
from django.db import IntegrityError
from django.utils import timezone

from ..models import Customer, Device, TelemetryData


@pytest.mark.django_db
def test_customer_creation_sets_created_at():
    c = Customer.objects.create(name="TestCo", email="testco@example.com")
    assert c.id is not None
    assert c.created_at is not None


@pytest.mark.django_db
def test_customer_email_unique():
    Customer.objects.create(name="A", email="dup@example.com")
    with pytest.raises(IntegrityError):
        Customer.objects.create(name="B", email="dup@example.com")


@pytest.mark.django_db
def test_device_creation_defaults(customer):
    d = Device.objects.create(
        serial_number="SN-XYZ",
        name="My Device",
        device_type="sensor",
        customer=customer,
    )
    assert d.id is not None
    assert d.last_seen is None


@pytest.mark.django_db
def test_device_serial_unique(customer):
    Device.objects.create(
        serial_number="SN-DUP",
        name="D1",
        device_type="sensor",
        customer=customer,
    )
    with pytest.raises(IntegrityError):
        Device.objects.create(
            serial_number="SN-DUP",
            name="D2",
            device_type="sensor",
            customer=customer,
        )


@pytest.mark.django_db
def test_telemetry_creation_sets_timestamp(device):
    before = timezone.now()
    t = TelemetryData.objects.create(
        device=device,
        metric_name="humidity",
        metric_value=61.2,
    )
    after = timezone.now()
    assert t.id is not None
    assert t.timestamp is not None
    assert before <= t.timestamp <= after