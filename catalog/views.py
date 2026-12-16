from django.http import Http404
from django.shortcuts import render

from arend.pages import data
from models import find_equipment_by_id


def home(request):
    return render(request, "home.html", {"title": "Главная"})


def catalog(request):
    items, _ = data()
    return render(request, "catalog/list.html", {"items": items, "title": "Каталог"})


def detail(request, pk):
    items, _ = data()
    item = find_equipment_by_id(items, pk)
    if not item:
        raise Http404
    return render(request, "catalog/detail.html", {"item": item, "title": item.name})
