import pytest
from ..models import Device


@pytest.mark.django_db
def test_create_device_invalid_device_type_returns_400(api_client, customer):
    url = "/api/devices/"
    payload = {
        "serial_number": "SN-BAD-TYPE",
        "name": "Bad",
        "device_type": "NOT_VALID",
        "customer": customer.id,
        "is_active": True,
    }
    resp = api_client.post(url, payload, format="json")
    assert resp.status_code == 400


@pytest.mark.django_db
def test_create_device_duplicate_serial_returns_400(api_client, customer):
    Device.objects.create(
        serial_number="SN-DUP-API",
        name="D1",
        device_type="sensor",
        customer=customer,
    )

    url = "/api/devices/"
    payload = {
        "serial_number": "SN-DUP-API",
        "name": "D2",
        "device_type": "sensor",
        "customer": customer.id,
    }
    resp = api_client.post(url, payload, format="json")
    assert resp.status_code == 400


@pytest.mark.django_db
def test_submit_telemetry_to_nonexistent_device_returns_404(api_client):
    url = "/api/devices/999999/telemetry/"
    payload = {"metric_name": "temperature", "metric_value": 1.0}
    resp = api_client.post(url, payload, format="json")
    assert resp.status_code == 404


@pytest.mark.django_db
def test_submit_telemetry_missing_metric_value_returns_400(api_client, device):
    url = f"/api/devices/{device.id}/telemetry/"
    payload = {"metric_name": "temperature"}  # metric_value نیست
    resp = api_client.post(url, payload, format="json")
    assert resp.status_code == 400


@pytest.mark.django_db
def test_telemetry_list_invalid_date_returns_400(api_client, device):
    url = f"/api/devices/{device.id}/telemetry/list/?start_date=NOT_A_DATE"
    resp = api_client.get(url)
    assert resp.status_code == 400