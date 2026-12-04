import init_django_orm  # noqa: F401

from django.db.models import QuerySet

from db.models import Actor, Genre


def main() -> QuerySet:
    genres = ["Western", "Action", "Dramma"]
    actors = [
        ("George", "Klooney"),
        ("Kianu", "Reaves"),
        ("Scarlett", "Keegan"),
        ("Will", "Smith"),
        ("Jaden", "Smith"),
        ("Scarlett", "Johansson"),
    ]

    for name in genres:
        Genre.objects.create(name=name)

    for first_name, last_name in actors:
        Actor.objects.create(first_name=first_name, last_name=last_name)

    genre_updates = [
        ("Dramma", "Drama"),
    ]
    actor_updates = [
        ("George", "Klooney", "George", "Clooney"),
        ("Kianu", "Reaves", "Keanu", "Reeves"),
    ]

    for old_name, new_name in genre_updates:
        Genre.objects.filter(name=old_name).update(name=new_name)

    for old_first, old_last, new_first, new_last in actor_updates:
        Actor.objects.filter(
            first_name=old_first,
            last_name=old_last,
        ).update(first_name=new_first, last_name=new_last)

    genres_to_delete = ["Action"]
    actor_first_names_to_delete = ["Scarlett"]

    for name in genres_to_delete:
        Genre.objects.filter(name=name).delete()

    for first_name in actor_first_names_to_delete:
        Actor.objects.filter(first_name=first_name).delete()

    return Actor.objects.filter(last_name="Smith").order_by("first_name")
