from datetime import timedelta

from django.utils.timezone import localdate

from rentals.forms import RentalFilterForm, RentalForm


def test_past(item, dates):
    data = dict(dates, equipment=item.pk, quantity=1, start_date=localdate() - timedelta(days=1))
    form = RentalForm(data)
    assert "start_date" in form.errors


def test_busy_and_cancel(rental, dates):
    data = dict(dates, equipment=rental.equipment_id, quantity=1)
    assert not RentalForm(data).is_valid()
    rental.status = "cancelled"
    rental.save()
    assert RentalForm(data).is_valid()


def test_edit_excludes_itself(rental, dates):
    data = dict(dates, equipment=rental.equipment_id, quantity=3)
    assert RentalForm(data, instance=rental).is_valid()


def test_return_day(rental):
    data = dict(equipment=rental.equipment_id, quantity=3, start_date=rental.end_date,
                end_date=rental.end_date + timedelta(days=1))
    assert RentalForm(data).is_valid()


def test_bad_input(item, dates):
    form = RentalForm(dict(dates, equipment=item.pk, end_date=dates["start_date"], quantity=1))
    assert "end_date" in form.errors
    assert not RentalFilterForm({"sort": "unknown"}).is_valid()
