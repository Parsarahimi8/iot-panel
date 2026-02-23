import datetime as dt
from django.utils.dateparse import parse_datetime, parse_date
from django.utils.timezone import make_aware, is_naive


def parse_to_aware_datetime(value: str):
    """
    Accepts:
      - ISO datetime: 2026-02-21T12:30:00Z or 2026-02-21T12:30:00
      - ISO date: YYYY-MM-DD (interpreted as 00:00:00)
    Returns aware datetime or None.
    """
    if not value:
        return None

    dtime = parse_datetime(value)
    if dtime is None:
        d = parse_date(value)
        if d is None:
            return None
        dtime = dt.datetime(d.year, d.month, d.day, 0, 0, 0)

    if is_naive(dtime):
        dtime = make_aware(dtime)

    return dtime