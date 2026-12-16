from django.contrib.auth.decorators import permission_required
from django.core.paginator import Paginator
from django.db.models import F, Q, Sum
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.utils.dateparse import parse_date
from django.views.generic import TemplateView

from arend.mixins import DataMixin

from .forms import PhotoForm
from .models import Equipment


class Home(DataMixin, TemplateView):
    template_name = "home.html"
    title = "Главная"


def catalog(request):
    try:
        day = parse_date(request.GET.get("date", "")) or timezone.localdate()
    except ValueError:
        day = timezone.localdate()
    query = request.GET.get("q", "").strip()
    category = request.GET.get("category", "")
    orders = {"name": "name", "price": "price_per_day", "expensive": "-price_per_day"}
    sort = request.GET.get("sort", "name")
    busy = Q(rentals__status="active", rentals__start_date__lte=day, rentals__end_date__gt=day)
    items = Equipment.objects.annotate(
        free=F("total_count") - Sum("rentals__quantity", filter=busy, default=0),
    ).filter(free__gt=0)
    if query:
        items = items.filter(
            Q(name__icontains=query) | Q(name__icontains=query.lower())
            | Q(name__icontains=query.capitalize())
        )
    if category:
        items = items.filter(category=category)
    items = items.order_by(orders.get(sort, "name"), "pk")
    page = Paginator(items, 6).get_page(request.GET.get("page"))
    return render(request, "catalog/list.html", {
        "items": page, "page_obj": page, "title": "Каталог", "day": day,
        "categories": Equipment.objects.order_by("category").values_list(
            "category", flat=True).distinct(),
    })


def detail(request, slug):
    item = get_object_or_404(Equipment, slug=slug)
    return render(request, "catalog/detail.html", {"item": item, "title": item.name})


@permission_required("catalog.upload_photo", raise_exception=True)
def photo(request, slug):
    item = get_object_or_404(Equipment, slug=slug)
    form = PhotoForm(request.POST or None, request.FILES or None, instance=item)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect(item)
    return render(request, "form.html", {"form": form, "title": "Фото снаряжения"})
