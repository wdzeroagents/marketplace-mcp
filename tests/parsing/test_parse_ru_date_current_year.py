"""parse_ru_date resolves «DD month» to the current-year ISO date."""

from __future__ import annotations

import datetime
from typing import TYPE_CHECKING, override

from marketplace_mcp.adapters.ozon.parsing.orders import parse_ru_date

if TYPE_CHECKING:
    import pytest


def test_parse_ru_date_current_year(monkeypatch: pytest.MonkeyPatch) -> None:
    class SeptemberDate(datetime.date):
        @classmethod
        @override
        def today(cls) -> SeptemberDate:
            return cls(2026, 9, 1)

    monkeypatch.setattr(datetime, "date", SeptemberDate)
    assert parse_ru_date("Получен 24 августа") == "2026-08-24"
