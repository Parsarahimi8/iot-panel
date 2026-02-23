from django.utils import timezone
from rest_framework import generics, status
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.pagination import PageNumberPagination
from drf_spectacular.utils import extend_schema

from ..models import Device, TelemetryData
from ..serializers import TelemetryCreateSerializer, TelemetryReadSerializer
from ..schema import TELEMETRY_RANGE_PARAMS, EXAMPLE_TELEMETRY_SUBMIT
from ..services import parse_to_aware_datetime
from django.db.models import Min, Max, Avg
from django.shortcuts import get_object_or_404

class TelemetrySubmitView(generics.CreateAPIView):
    """
    Exact endpoint (per task):
      - POST /api/devices/{id}/telemetry/
    Business rule:
      - after saving telemetry, update device.last_seen
    """
    serializer_class = TelemetryCreateSerializer
    permission_classes = [AllowAny]  # Part 8 می‌بندیم

    @extend_schema(
        summary="Submit telemetry data",
        description=(
            "Submits telemetry for a device. Server sets timestamp.\n\n"
            "Business rule: updates device.last_seen after ingest."
        ),
        tags=["Telemetry"],
        examples=[EXAMPLE_TELEMETRY_SUBMIT],
    )
    def post(self, request, *args, **kwargs):
        return super().post(request, *args, **kwargs)

    def perform_create(self, serializer):
        # device comes from URL: /api/devices/<pk>/telemetry/
        device = get_object_or_404(Device, pk=self.kwargs["pk"])

        # Save telemetry and attach device from URL
        telemetry = serializer.save(device=device)

        # Update last_seen
        device.last_seen = timezone.now()
        device.save(update_fields=["last_seen"])


class DeviceTelemetryListView(generics.ListAPIView):
    """
    Exact endpoint (per task):
      - GET /api/devices/{id}/telemetry/?start_date=&end_date=
    Supports date range filtering + pagination.
    """
    permission_classes = [AllowAny]
    serializer_class = TelemetryReadSerializer

    @extend_schema(
        summary="Get telemetry for a device",
        description="Returns telemetry for a specific device. Supports optional date range filtering.",
        tags=["Telemetry"],
        parameters=TELEMETRY_RANGE_PARAMS,
    )
    def get(self, request, *args, **kwargs):
        return super().get(request, *args, **kwargs)

    def get_queryset(self):
        device_id = self.kwargs["pk"]
        try:
            device = Device.objects.get(pk=device_id)
        except Device.DoesNotExist:
            # ListAPIView اجازه raise 404 استاندارد میده:
            from django.http import Http404
            raise Http404("Device not found.")

        start_raw = self.request.query_params.get("start_date")
        end_raw = self.request.query_params.get("end_date")

        start_dt = parse_to_aware_datetime(start_raw) if start_raw else None
        end_dt = parse_to_aware_datetime(end_raw) if end_raw else None

        if (start_raw and start_dt is None) or (end_raw and end_dt is None):
            # برای ListAPIView بهترین کار اینه که ValidationError بدیم
            from rest_framework.exceptions import ValidationError
            raise ValidationError({"detail": "Invalid date format. Use ISO datetime or YYYY-MM-DD."})

        if start_dt and end_dt and start_dt > end_dt:
            from rest_framework.exceptions import ValidationError
            raise ValidationError({"detail": "start_date cannot be after end_date."})

        qs = TelemetryData.objects.filter(device=device).order_by("-timestamp")
        if start_dt:
            qs = qs.filter(timestamp__gte=start_dt)
        if end_dt:
            qs = qs.filter(timestamp__lte=end_dt)

        return qs



class DeviceTelemetryStatsView(generics.GenericAPIView):
    """
    Part 6 endpoint (per task):
      - GET /api/devices/{pk}/telemetry/stats/?start_date=&end_date=
    Returns:
      - min, max, avg per metric_name
    """
    permission_classes = [AllowAny]

    @extend_schema(
        summary="Telemetry statistics for a device",
        description=(
            "Returns aggregated telemetry statistics (min/max/avg) grouped by metric_name.\n"
            "Supports optional date range filtering: start_date/end_date."
        ),
        tags=["Telemetry"],
        parameters=TELEMETRY_RANGE_PARAMS,
    )
    def get(self, request, pk, *args, **kwargs):
        # device existence (get_object_or_404 returns 404 automatically)
        device = get_object_or_404(Device, pk=pk)

        start_raw = request.query_params.get("start_date")
        end_raw = request.query_params.get("end_date")

        start_dt = parse_to_aware_datetime(start_raw) if start_raw else None
        end_dt = parse_to_aware_datetime(end_raw) if end_raw else None

        # invalid parse -> client error
        if (start_raw and start_dt is None) or (end_raw and end_dt is None):
            return Response(
                {"detail": "Invalid date format. Use ISO datetime or YYYY-MM-DD."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        if start_dt and end_dt and start_dt > end_dt:
            return Response(
                {"detail": "start_date cannot be after end_date."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        qs = TelemetryData.objects.filter(device=device)
        if start_dt:
            qs = qs.filter(timestamp__gte=start_dt)
        if end_dt:
            qs = qs.filter(timestamp__lte=end_dt)

        # group by metric_name and aggregate
        stats = (
            qs.values("metric_name")
            .annotate(
                min=Min("metric_value"),
                max=Max("metric_value"),
                avg=Avg("metric_value"),
            )
            .order_by("metric_name")
        )

        return Response(list(stats), status=status.HTTP_200_OK)