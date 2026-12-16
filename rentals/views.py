from django.http import Http404
from django.shortcuts import render

from arend.pages import data


def rentals(request):
    _, rows = data()
    return render(request, "rentals/list.html", {"rentals": rows, "title": "Аренды"})


def detail(request, pk):
    _, rows = data()
    for row in rows:
        if row.id == pk:
            return render(request, "rentals/detail.html", {"rental": row, "title": "Аренда"})
    raise Http404
