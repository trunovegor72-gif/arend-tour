from django.http import Http404
from django.utils.html import format_html, format_html_join

from arend.pages import data, page
from models import find_equipment_by_id


def home(request):
    return page("Прокат туристического снаряжения", "<p>Выберите снаряжение в каталоге.</p>")


def catalog(request):
    items, _ = data()
    links = format_html_join("", '<p><a href="/catalog/{}/">{}</a></p>',
                             ((item.id, item.name) for item in items))
    return page("Каталог", links)


def detail(request, pk):
    items, _ = data()
    item = find_equipment_by_id(items, pk)
    if not item:
        raise Http404
    return page("Снаряжение", format_html("<p>{}</p>", item))
