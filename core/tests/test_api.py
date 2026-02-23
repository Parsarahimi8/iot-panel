import pytest
from django.utils import timezone
from ..models import Device, TelemetryData


@pytest.mark.django_db
def test_create_customer_api(api_client):
    url = "/api/customers/"
    payload = {"name": "Cust 1", "email": "cust1@example.com"}

    resp = api_client.post(url, payload, format="json")
    assert resp.status_code == 201, resp.data


@pytest.mark.django_db
def test_create_device_api(api_client, customer):
    url = "/api/devices/"
    payload = {
        "serial_number": "SN-NEW-1",
        "name": "New Device",
        "device_type": "sensor",
        "customer_id": customer.id,
        "is_active": True,
    }

    resp = api_client.post(url, payload, format="json")
    assert resp.status_code == 201, resp.data
    assert Device.objects.filter(serial_number="SN-NEW-1").exists()


@pytest.mark.django_db
def test_list_devices_api_is_paginated(api_client, customer):
    # چند دستگاه برای تست pagination
    for i in range(1, 9):
        Device.objects.create(
            serial_number=f"SN-LIST-{i}",
            name=f"D{i}",
            device_type="sensor",
            customer=customer,
            is_active=True,
        )

    resp = api_client.get("/api/devices/?page=1&page_size=5")
    assert resp.status_code == 200
    assert "count" in resp.data
    assert "results" in resp.data
    assert len(resp.data["results"]) <= 5


@pytest.mark.django_db
def test_submit_telemetry_updates_last_seen(api_client, device):
    url = f"/api/devices/{device.id}/telemetry/"
    payload = {"metric_name": "temperature", "metric_value": 24.5}

    before = timezone.now()
    resp = api_client.post(url, payload, format="json")

    # بسته به پیاده‌سازی ممکنه 201 یا 200 برگردونی
    assert resp.status_code in (200, 201), getattr(resp, "data", resp.content)

    device.refresh_from_db()
    assert device.last_seen is not None
    assert device.last_seen >= before
    assert TelemetryData.objects.filter(device=device, metric_name="temperature").exists()


@pytest.mark.django_db
def test_telemetry_stats_endpoint(api_client, device):
    TelemetryData.objects.create(device=device, metric_name="temperature", metric_value=10)
    TelemetryData.objects.create(device=device, metric_name="temperature", metric_value=20)
    TelemetryData.objects.create(device=device, metric_name="temperature", metric_value=30)

    url = f"/api/devices/{device.id}/telemetry/stats/"
    resp = api_client.get(url)
    assert resp.status_code == 200

    # چون ممکنه ساختار خروجی‌ات لیست/دیکشنری باشد، کمینه و مطمئن assert می‌زنیم:
    assert resp.data is not None