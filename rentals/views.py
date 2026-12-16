from django.core.paginator import Paginator
from django.db.models import Count, Q, Sum
from django.shortcuts import get_object_or_404, render

from catalog.models import Equipment

from .models import Rental

ORDERS = {"date": "-start_date", "name": "equipment__name", "owner": "owner__display_name"}


def rentals(request):
    rows = Rental.objects.with_details()
    search = request.GET.get("q", "").strip()
    if search:
        rows = rows.filter(Q(equipment__name__icontains=search)
                           | Q(owner__display_name__icontains=search))
    status = request.GET.get("status", "")
    if status in Rental.Status.values:
        rows = rows.filter(status=status)
    order = ORDERS.get(request.GET.get("sort"), "-start_date")
    page = Paginator(rows.order_by(order, "-pk"), 5).get_page(request.GET.get("page"))
    return render(request, "rentals/list.html", {
        "rentals": page, "page_obj": page, "title": "Аренды", "statuses": Rental.Status.choices,
    })


def detail(request, pk):
    row = get_object_or_404(Rental.objects.with_details(), pk=pk)
    return render(request, "rentals/detail.html", {"rental": row, "title": "Аренда"})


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
