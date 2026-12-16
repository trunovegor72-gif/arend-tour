import pytest


def test_links(rental, owner, item):
    assert rental in owner.rentals.all()
    assert rental in item.rentals.all()
    assert item.name in str(rental)
    assert rental.cost() == 1350


@pytest.mark.parametrize("status,expected", [
    ("active", True), ("completed", False), ("cancelled", False),
])
def test_active(rental, status, expected):
    rental.status = status
    rental.save()
    assert rental.owner.rentals.active().exists() == expected
