from datetime import timedelta

import pytest
from django.utils.timezone import localdate

from catalog.models import Equipment
from rentals.models import Rental
from users.models import User


@pytest.fixture
def owner(db):
    return User.objects.create_user("egor", email="egor@example.org")


@pytest.fixture
def other(db):
    return User.objects.create_user("ivan")


@pytest.fixture
def item(db):
    return Equipment.objects.create(
        name="Спальный мешок", slug="bag", category="Спальники",
        price_per_day=150, total_count=3,
    )


@pytest.fixture
def dates():
    start = localdate() + timedelta(days=2)
    return {"start_date": start, "end_date": start + timedelta(days=3)}


@pytest.fixture
def rental(owner, item, dates):
    return Rental.objects.create(owner=owner, equipment=item, quantity=3, **dates)


@pytest.fixture
def logged(client, owner):
    client.force_login(owner)
    return client

@pytest.fixture
def other_rental(other, item, dates):
    return Rental.objects.create(
        owner=other,
        equipment=item,
        quantity=1,
        **dates,
    )
