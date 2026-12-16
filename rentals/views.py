from django.core.paginator import Paginator
from django.db.models import Count, Q, Sum
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from catalog.models import Equipment

from .forms import RentalFilterForm, RentalForm
from .models import Rental


def rentals(request):
    form = RentalFilterForm(request.GET)
    rows = form.apply(Rental.objects.with_details())
    page = Paginator(rows, 5).get_page(request.GET.get("page"))
    return render(request, "rentals/list.html", {
        "rentals": page, "page_obj": page, "title": "Аренды", "form": form,
    })


def detail(request, pk):
    row = get_object_or_404(Rental.objects.with_details(), pk=pk)
    return render(request, "rentals/detail.html", {"rental": row, "title": "Аренда"})


def create(request):
    initial = {"equipment": request.GET.get("equipment")}
    form = RentalForm(request.POST if request.method == "POST" else None, initial=initial)
    if request.method == "POST" and form.is_valid():
        row = form.save()
        return redirect("rentals:detail", pk=row.pk)
    return render(request, "form.html", {"form": form, "title": "Оформление аренды"})


def edit(request, pk):
    row = get_object_or_404(Rental.objects.active(), pk=pk)
    form = RentalForm(request.POST if request.method == "POST" else None, instance=row)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("rentals:detail", pk=pk)
    return render(request, "form.html", {"form": form, "title": "Редактирование аренды"})


@require_POST
def cancel(request, pk):
    row = get_object_or_404(Rental.objects.active(), pk=pk)
    row.status = Rental.Status.CANCELLED
    row.save(update_fields=["status"])
    return redirect("rentals:detail", pk=pk)


def stats(request):
    groups = Equipment.objects.values("id", "name").annotate(
        amount=Count("rentals", filter=~Q(rentals__status=Rental.Status.CANCELLED)),
    ).filter(amount__gt=0).order_by("-amount", "name")
    totals = Rental.objects.aggregate(
        active=Count("pk", filter=Q(status=Rental.Status.ACTIVE)),
        cancelled=Count("pk", filter=Q(status=Rental.Status.CANCELLED)),
        completed=Count("pk", filter=Q(status=Rental.Status.COMPLETED)),
    )
    stock = Equipment.objects.aggregate(units=Sum("total_count", default=0))
    return render(request, "rentals/stats.html", {
        "groups": groups, "totals": totals, "stock": stock, "title": "Статистика",
    })
