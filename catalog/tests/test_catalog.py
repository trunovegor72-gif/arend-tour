import pytest
from django.urls import reverse


def test_card(client, item):
    assert item.get_absolute_url() == "/catalog/bag/"
    response = client.get(item.get_absolute_url())
    assert response.context["item"] == item
    assert client.get("/catalog/missing/").status_code == 404
    item.refresh_from_db()
    assert item.daily_value == 450


def test_search(client, item):
    response = client.get(reverse("catalog:list"), {"q": "МЕШОК"})
    assert list(response.context["items"]) == [item]


@pytest.mark.parametrize("status,available", [
    ("active", False), ("completed", True), ("cancelled", True),
])
def test_stock(client, rental, status, available):
    rental.status = status
    rental.save()
    response = client.get(reverse("catalog:list"), {"date": rental.start_date})
    assert bool(response.context["items"]) == available


def test_bad_date(client, item):
    response = client.get(reverse("catalog:list"), {"date": "2026-02-31"})
    assert response.status_code == 200
