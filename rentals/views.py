from django.http import Http404
from django.utils.html import format_html, format_html_join

from arend.pages import data, page


def rentals(request):
    _, rows = data()
    links = format_html_join("", '<p><a href="/rentals/{}/">{}</a></p>',
                             ((row.id, row) for row in rows))
    return page("Аренды", links)


def detail(request, pk):
    _, rows = data()
    for row in rows:
        if row.id == pk:
            return page("Аренда", format_html("<p>{}</p>", row))
    raise Http404
