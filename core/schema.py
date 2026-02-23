from drf_spectacular.utils import OpenApiParameter, OpenApiExample

# /api/devices/ filtering + pagination
DEVICE_LIST_PARAMS = [
    OpenApiParameter(name="customer_id", type=int, required=False, description="Filter by customer id"),
    OpenApiParameter(name="device_type", type=str, required=False, description="sensor | gateway | actuator"),
    OpenApiParameter(name="is_active", type=bool, required=False, description="true | false"),
    OpenApiParameter(name="page", type=int, required=False, description="Page number"),
]

# /api/devices/{id}/telemetry/ date range + pagination
TELEMETRY_RANGE_PARAMS = [
    OpenApiParameter(name="start_date", type=str, required=False, description="ISO datetime or YYYY-MM-DD"),
    OpenApiParameter(name="end_date", type=str, required=False, description="ISO datetime or YYYY-MM-DD"),
    OpenApiParameter(name="page", type=int, required=False, description="Page number"),
]

EXAMPLE_CUSTOMER_CREATE = OpenApiExample(
    "Create customer",
    value={"name": "ACME Corp", "email": "ops@acme.com"},
    request_only=True,
)

EXAMPLE_DEVICE_CREATE = OpenApiExample(
    "Register device",
    value={
        "serial_number": "SN-001",
        "name": "Temp Sensor 1",
        "device_type": "sensor",
        "is_active": True,
        "customer_id": 1,
    },
    request_only=True,
)

EXAMPLE_TELEMETRY_SUBMIT = OpenApiExample(
    "Submit telemetry",
    value={"device_id": 1, "metric_name": "temperature", "metric_value": 23.5},
    request_only=True,
)