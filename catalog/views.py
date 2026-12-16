from contextlib import closing
from datetime import date

from django.http import Http404
from django.shortcuts import render

from db.database import connect


def home(request):
    return render(request, "home.html", {"title": "Главная"})


def catalog(request):
    try:
        day = date.fromisoformat(request.GET.get("date", ""))
    except ValueError:
        day = date.today()
    with closing(connect()) as db:
        items = db.execute("""
            SELECT e.*, e.total_count - COALESCE(SUM(r.quantity), 0) AS free
            FROM equipment e LEFT JOIN rentals r ON e.id = r.equipment_id
              AND r.is_closed = 0 AND r.start_date <= ? AND r.end_date > ?
            GROUP BY e.id HAVING free > 0 ORDER BY e.name
        """, (day.isoformat(), day.isoformat())).fetchall()
    return render(request, "catalog/list.html", {
        "items": items, "title": "Каталог", "day": day,
    })


def detail(request, pk):
    with closing(connect()) as db:
        item = db.execute("SELECT * FROM equipment WHERE id = ?", (pk,)).fetchone()
    if not item:
        raise Http404
    return render(request, "catalog/detail.html", {"item": item, "title": item["name"]})
