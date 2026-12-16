import pytest
from django.core import mail
from django.core.management import call_command
from django.urls import reverse

from users.models import User


@pytest.mark.django_db
def test_registration_and_login(client):
    password = "RiverLake498"
    data = {"username": "test", "email": "test@example.org",
            "password1": password, "password2": password}
    assert client.post(reverse("register"), data).url == reverse("registered")
    user = User.objects.get(username="test")
    assert user.password != password and user.check_password(password)
    client.post(reverse("login"), {"username": "test", "password": password})
    assert client.get(reverse("profile")).status_code == 200
    client.post(reverse("logout"))
    assert client.get(reverse("profile")).status_code == 302


def test_profile(logged, owner):
    logged.post(reverse("profile"), {
        "display_name": "Егор", "email": "new@example.org", "username": "another",
    })
    owner.refresh_from_db()
    assert owner.username == "egor"
    assert owner.display_name == "Егор"
    assert owner.email == "new@example.org"


def test_group(owner):
    call_command("setup_group", owner.username)
    assert owner.has_perm("catalog.upload_photo")


def test_reset(client, owner):
    owner.set_password("RiverLake498")
    owner.save()
    client.post(reverse("password_reset"), {"email": owner.email})
    assert len(mail.outbox) == 1
    link = next(line for line in mail.outbox[0].body.splitlines() if line.startswith("http"))
    change_url = client.get(link).url
    password = "Trekking2008"
    response = client.post(change_url, {"new_password1": password, "new_password2": password})
    assert response.url == reverse("password_reset_complete")
    owner.refresh_from_db()
    assert owner.check_password(password)
