from django.urls import path
from .views.customers import CustomersListCreateView
from .views.devices import DevicesListCreateView, DeviceDetailView
from .views.telemetry import TelemetrySubmitView, DeviceTelemetryListView, DeviceTelemetryStatsView

urlpatterns = [
    path("customers/", CustomersListCreateView.as_view(), name="customers-list-create"),
    path("devices/", DevicesListCreateView.as_view(), name="devices-list-create"),
    path("devices/<int:id>/", DeviceDetailView.as_view(), name="device-detail"),
    path("telemetry/", TelemetrySubmitView.as_view(), name="telemetry-submit"),
    path("devices/<int:id>/telemetry/", DeviceTelemetryListView.as_view(), name="device-telemetry-list"),

    # Part 6: telemetry stats
    path("devices/<int:id>/telemetry/stats/", DeviceTelemetryStatsView.as_view(), name="device-telemetry-stats"),
]