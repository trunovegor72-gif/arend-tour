from django.core.paginator import Paginator
from django.db.models import Count, Q, Sum
from django.shortcuts import get_object_or_404, render

from catalog.models import Equipment

from .models import Rental


def rentals(request):
    rows = Rental.objects.select_related("equipment", "owner")
    search = request.GET.get("q", "").strip()
    if search:
        rows = rows.filter(Q(equipment__name__icontains=search)
                           | Q(owner__display_name__icontains=search))
    if request.GET.get("active"):
        rows = rows.exclude(is_closed=True)
    if request.GET.get("sort") == "name":
        rows = rows.order_by("equipment__name", "-start_date", "pk")
    page = Paginator(rows, 5).get_page(request.GET.get("page"))
    return render(request, "rentals/list.html", {
        "rentals": page, "page_obj": page, "title": "Аренды",
    })


def detail(request, pk):
    row = get_object_or_404(Rental.objects.select_related("equipment", "owner"), pk=pk)
    return render(request, "rentals/detail.html", {"rental": row, "title": "Аренда"})


def stats(request):
    groups = Equipment.objects.values("id", "name").annotate(
        amount=Count("rentals"),
    ).filter(amount__gt=0).order_by("-amount", "name")
    totals = Rental.objects.filter(is_closed=False).aggregate(
        amount=Count("pk"), units=Sum("quantity", default=0),
    )
    return render(request, "rentals/stats.html", {
        "groups": groups, "totals": totals, "title": "Статистика",
    })
