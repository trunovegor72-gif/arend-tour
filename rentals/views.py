from contextlib import closing

from django.http import Http404
from django.shortcuts import render

from db.database import connect

QUERY = """
    SELECT r.*, e.name AS item_name, c.name AS client_name,
           e.price_per_day * r.quantity * (julianday(end_date) - julianday(start_date))
           * CASE WHEN julianday(end_date) - julianday(start_date) >= 7
                  THEN 0.9 ELSE 1 END AS cost
    FROM rentals r JOIN equipment e ON e.id = r.equipment_id
    JOIN clients c ON c.id = r.client_id
"""


def rentals(request):
    with closing(connect()) as db:
        rows = db.execute(QUERY + " ORDER BY r.start_date DESC").fetchall()
    return render(request, "rentals/list.html", {"rentals": rows, "title": "Аренды"})


def detail(request, pk):
    with closing(connect()) as db:
        row = db.execute(QUERY + " WHERE r.id = ?", (pk,)).fetchone()
    if not row:
        raise Http404
    return render(request, "rentals/detail.html", {"rental": row, "title": "Аренда"})


def stats(request):
    with closing(connect()) as db:
        groups = db.execute("""
            SELECT e.name, COUNT(r.id) AS amount FROM equipment e
            JOIN rentals r ON r.equipment_id = e.id GROUP BY e.id ORDER BY amount DESC
        """).fetchall()
    return render(request, "rentals/stats.html", {"groups": groups, "title": "Статистика"})
