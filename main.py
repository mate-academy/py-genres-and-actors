from django.template.defaultfilters import first

import init_django_orm  # noqa: F401

from django.db.models import QuerySet
from db.models import Genre, Actor


def main() -> QuerySet:
    genres_data = [
        ("Western",),
        ("Action",),
        ("Dramma",),
    ]

    actors_data = [
        ("George", "Klooney"),
        ("Kianu", "Reaves"),
        ("Will", "Smith"),
        ("Jaden", "Smith"),
    ]

    actress_data = [
        ("Scarlett", "Keegan"),
        ("Scarlett", "Johansson"),
    ]

    for (name,) in genres_data:
        Genre.objects.create(name=name)

    for first, last in actors_data:
        Actor.objects.create(first_name=first, last_name=last)

    for first, last in actress_data:
        Actor.objects.create(first_name=first, last_name=last)

    Genre.objects.filter(name="Dramma").update(name="Drama")
    Actor.objects.filter(first_name="George", last_name="Klooney").update(last_name="Clooney")
    Actor.objects.filter(first_name="Kianu", last_name="Reaves").update(first_name="Keanu", last_name="Reeves")

    Genre.objects.filter(name="Action").delete()
    Actor.objects.filter(first_name="Scarlett").delete()

    result = Actor.objects.filter(last_name="Smith").order_by("first_name")
    return result