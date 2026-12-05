import init_django_orm  # noqa: F401

from django.db.models import QuerySet
from db.models import Genre, Actor

list_of_genres = [("Western"), ("Action"), ("Dramma")]
list_of_actors = [
    ("George", "Klooney"),
    ("Kianu", "Reaves"),
    ("Scarlett", "Keegan"),
    ("Will", "Smith"),
    ("Jaden", "Smith"),
    ("Scarlett", "Johansson")
]


def main() -> QuerySet:
    for item in list_of_genres:
        Genre.objects.create(name=item)

    for name, surname in list_of_actors:
        Actor.objects.create(first_name=name, last_name=surname)

    Genre.objects.filter(
        name="Dramma"
    ).update(name="Drama")

    Actor.objects.filter(
        last_name="Klooney"
    ).update(last_name="Clooney")

    Actor.objects.filter(
        first_name="Kianu",
        last_name="Reaves"
    ).update(first_name="Keanu", last_name="Reeves")

    Genre.objects.filter(
        name="Action"
    ).delete()

    Actor.objects.filter(
        first_name="Scarlett"
    ).delete()

    return Actor.objects.all().filter(
        last_name="Smith"
    ).order_by("first_name")
