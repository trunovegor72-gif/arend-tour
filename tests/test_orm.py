from datetime import date

import pytest

from catalog.models import Equipment
from rentals.models import Rental
from users.models import User


@pytest.mark.django_db
def test_rental_crud():
    owner = User.objects.create_user("test")
    item = Equipment.objects.create(
        name="Тент", slug="tent", category="Тенты", price_per_day=100, total_count=3,
    )
    rental = Rental.objects.create(owner=owner, equipment=item, start_date=date(2026, 9, 1),
                                   end_date=date(2026, 9, 8))
    assert item.rentals.get() == owner.rentals.get()
    assert rental.cost() == 630
    rental.quantity = 2
    rental.save()
    assert Rental.objects.get(pk=rental.pk).quantity == 2
    rental.delete()
    assert not owner.rentals.exists()
