from django.conf import settings
from django.http import HttpResponse

from storage import load_clients, load_equipment, load_rentals


def data():
    folder = settings.BASE_DIR / "data"
    items = load_equipment(folder / "equipment.json")
    clients = load_clients(folder / "clients.json")
    return items, load_rentals(folder / "rentals.json", items, clients)


def page(title, content):
    return HttpResponse(f"""<!doctype html>
<html lang="ru"><head><meta charset="utf-8"><title>{title}</title>
<link rel="stylesheet"
 href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css">
<style>nav a {{margin-right: 1em}} h1 {{color: #165248}}</style></head>
<body class="container py-4">
<nav class="mb-4"><a href="/">Главная</a><a href="/catalog/">Каталог</a>
<a href="/rentals/">Аренды</a></nav>
<h1>{title}</h1>{content}</body></html>""")
