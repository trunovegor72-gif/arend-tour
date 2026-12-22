import pytest
from django.urls import reverse

from rentals.models import Rental


def test_personal_list(logged, rental, other, dates, item):
    Rental.objects.create(owner=other, equipment=item, status="cancelled", **dates)
    response = logged.get(reverse("rentals:list"))
    assert list(response.context["rentals"]) == [rental]
    assert logged.get(rental.get_absolute_url()).context["rental"] == rental


def test_create_and_edit(logged, owner, other, dates, item):
    data = dict(dates, equipment=item.pk, quantity=2, owner=other.pk)
    response = logged.post(reverse("rentals:create"), data)
    row = Rental.objects.get()
    assert response.url == row.get_absolute_url()
    assert row.owner == owner
    logged.post(reverse("rentals:edit", args=[row.pk]), dict(data, quantity=1))
    row.refresh_from_db()
    assert row.owner == owner and row.quantity == 1


@pytest.mark.parametrize("name,method", [
    ("detail", "get"), ("edit", "get"), ("edit", "post"), ("cancel", "post"),
])
def test_other_user(client, other, rental, name, method):
    client.force_login(other)
    url = reverse("rentals:" + name, args=[rental.pk])
    assert getattr(client, method)(url).status_code == 404
    rental.refresh_from_db()
    assert rental.status == "active"


def test_cancel(logged, rental):
    url = reverse("rentals:cancel", args=[rental.pk])
    assert logged.get(url).status_code == 405
    assert logged.post(url).status_code == 302
    rental.refresh_from_db()
    assert rental.status == "cancelled"
    assert logged.post(url).status_code == 404


def test_pagination(logged, item, owner, dates):
    for _ in range(6):
        Rental.objects.create(owner=owner, equipment=item, status="cancelled", **dates)
    response = logged.get(reverse("rentals:list"), {"status": "cancelled", "sort": "name"})
    assert len(response.context["rentals"]) == 5
    assert "status=cancelled&amp;sort=name&amp;page=2" in response.content.decode()

def test_other_user_rental_list(client, other, other_rental):
    client.force_login(other)

    response = client.get(reverse("rentals:list"))

    assert response.status_code == 200
    assert other_rental in response.context["rentals"]
    assert other_rental.owner == other