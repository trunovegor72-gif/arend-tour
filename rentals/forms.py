from django import forms
from django.db.models import Q
from django.utils import timezone

from .models import Rental

ORDERS = {
    "date": ("По дате", "-start_date"),
    "name": ("По названию", "equipment__name"),
}


class RentalFilterForm(forms.Form):
    q = forms.CharField(label="Снаряжение", max_length=80, required=False)
    status = forms.ChoiceField(label="Статус", required=False,
                               choices=[("", "Все")] + Rental.Status.choices)
    sort = forms.ChoiceField(label="Сортировка", required=False,
                             choices=[(key, value[0]) for key, value in ORDERS.items()])

    def apply(self, rows):
        if not self.is_valid():
            return rows.none()
        query = self.cleaned_data["q"]
        if query:
            rows = rows.filter(
                Q(equipment__name__icontains=query) | Q(equipment__name__icontains=query.lower())
                | Q(equipment__name__icontains=query.capitalize())
                | Q(equipment__category__icontains=query.capitalize())
            )
        status = self.cleaned_data["status"]
        if status:
            rows = rows.filter(status=status)
        order = self.cleaned_data["sort"] or "date"
        return rows.order_by(ORDERS[order][1], "-pk")


class RentalForm(forms.ModelForm):
    class Meta:
        model = Rental
        fields = ["equipment", "quantity", "start_date", "end_date"]
        widgets = {
            field: forms.DateInput(format="%Y-%m-%d", attrs={"type": "date"})
            for field in ("start_date", "end_date")
        }

    def clean_start_date(self):
        day = self.cleaned_data["start_date"]
        if day < timezone.localdate():
            raise forms.ValidationError("Дата выдачи уже прошла.")
        return day

    def clean(self):
        data = super().clean()
        item, count = data.get("equipment"), data.get("quantity")
        start, end = data.get("start_date"), data.get("end_date")
        if not all((item, count, start, end)):
            return data
        if end <= start:
            self.add_error("end_date", "Возврат должен быть позже выдачи.")
            return data
        rows = item.rentals.overlapping(start, end).exclude(pk=self.instance.pk)
        # В день возврата снаряжение снова свободно.
        changes = {}
        for row in rows:
            changes[row.start_date] = changes.get(row.start_date, 0) + row.quantity
            changes[row.end_date] = changes.get(row.end_date, 0) - row.quantity
        taken = peak = 0
        for day in sorted(changes):
            taken += changes[day]
            peak = max(peak, taken)
        if count > item.total_count - peak:
            raise forms.ValidationError(
                f"На выбранные даты свободно {item.total_count - peak} шт."
            )
        return data
