from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .views.auth import RegisterView

from .views.customers import CustomersListCreateView
from .views.devices import DevicesListCreateView, DeviceDetailView
from .views.telemetry import (
    DeviceTelemetryListView,
    DeviceTelemetryStatsView,
    TelemetrySubmitView,
)

urlpatterns = [
    # Customers
    path("customers/", CustomersListCreateView.as_view(), name="customers-list-create"),

    # Devices
    path("devices/", DevicesListCreateView.as_view(), name="devices-list-create"),
    path("devices/<int:pk>/", DeviceDetailView.as_view(), name="device-detail"),

    # Telemetry
    path(
        "devices/<int:pk>/telemetry/",
        TelemetrySubmitView.as_view(),
        name="telemetry-submit",
    ),
    path(
        "devices/<int:pk>/telemetry/list/",
        DeviceTelemetryListView.as_view(),
        name="device-telemetry-list",
    ),
    path(
        "devices/<int:pk>/telemetry/stats/",
        DeviceTelemetryStatsView.as_view(),
        name="device-telemetry-stats",
    ),
# Auth (JWT)
    path("auth/register/", RegisterView.as_view(), name="auth-register"),
    path("auth/login/", TokenObtainPairView.as_view(), name="auth-login"),
    path("auth/refresh/", TokenRefreshView.as_view(), name="auth-refresh"),
]
