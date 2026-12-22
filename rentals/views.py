from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Count, Q, Sum
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from django.views.generic import CreateView, DetailView, ListView, UpdateView

from arend.mixins import DataMixin
from catalog.models import Equipment

from .forms import RentalFilterForm, RentalForm
from .models import Rental


class OwnerMixin(LoginRequiredMixin, DataMixin):
    def get_queryset(self):
        return Rental.objects.with_details().filter(owner=self.request.user)


class RentalList(OwnerMixin, ListView):
    title = "Мои аренды"
    template_name = "rentals/list.html"
    context_object_name = "rentals"

    def get_queryset(self):
        self.form = RentalFilterForm(self.request.GET)
        return self.form.apply(super().get_queryset())

    def get_context_data(self, **kwargs):
        context = super().get_context_data(form=self.form, **kwargs)
        context["text"] = "Проверка контекста"
        return context

class RentalDetail(OwnerMixin, DetailView):
    title = "Аренда"
    template_name = "rentals/detail.html"


class RentalCreate(LoginRequiredMixin, DataMixin, CreateView):
    title = "Оформление аренды"
    template_name = "form.html"
    form_class = RentalForm

    def get_initial(self):
        return {"equipment": self.request.GET.get("equipment")}

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)


class RentalUpdate(OwnerMixin, UpdateView):
    title = "Редактирование аренды"
    template_name = "form.html"
    form_class = RentalForm

    def get_queryset(self):
        return super().get_queryset().active()


@login_required
@require_POST
def cancel(request, pk):
    row = get_object_or_404(Rental.objects.active(), pk=pk, owner=request.user)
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
