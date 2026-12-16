import pytest
from django.urls import reverse


@pytest.mark.django_db
@pytest.mark.parametrize("name", ["home", "catalog:list", "rentals:stats", "login", "register"])
def test_public(client, name):
    assert client.get(reverse(name)).status_code == 200


@pytest.mark.parametrize("name", ["list", "create", "detail", "edit", "cancel"])
def test_login_required(client, name):
    args = [] if name in ("list", "create") else [1]
    url = reverse("rentals:" + name, args=args)
    assert client.get(url).url == reverse("login") + "?next=" + url


def test_missing(logged):
    assert logged.get(reverse("rentals:detail", args=[999])).status_code == 404
