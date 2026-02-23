from .customers import CustomersListCreateView
from .devices import DevicesListCreateView, DeviceDetailView
from .telemetry import TelemetrySubmitView, DeviceTelemetryListView

__all__ = [
    "CustomersListCreateView",
    "DevicesListCreateView",
    "DeviceDetailView",
    "TelemetrySubmitView",
    "DeviceTelemetryListView",
]