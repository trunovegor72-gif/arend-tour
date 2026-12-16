import pytest

from pr2.rental import available, close, cost, rent

ITEM = {"id": 1, "price_per_day": 450, "total_count": 3}


def test_price():
    assert cost(450, 2, "2026-09-12", "2026-09-15") == 2700


def test_bad_dates():
    with pytest.raises(ValueError):
        cost(450, 2, "2026-09-15", "2026-09-12")


def test_return():
    rows = []
    rent(rows, ITEM, 1, 2, "2026-09-12", "2026-09-15")
    assert available(ITEM, rows) == 1
    assert close(rows, 1)
    assert available(ITEM, rows) == 3
    assert not close(rows, 1)


def test_too_many():
    with pytest.raises(ValueError):
        rent([], ITEM, 1, 4, "2026-09-12", "2026-09-15")
