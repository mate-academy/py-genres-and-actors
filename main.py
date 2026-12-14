import init_django_orm  # noqa: F401

from django.db.models import QuerySet

from db.models import Genre, Actor


def main() -> QuerySet:
    genre_list = ["Western", "Action", "Dramma"]
    actor_list = ["George Klooney", "Kianu Reaves", "Scarlett Keegan", "Will Smith", "Jaden Smith", "Scarlett Johansson"]
    for genre in genre_list:
        Genre.objects.create(name=genre)
    for actor in actor_list:
        actor_first_name = actor.split()[0]
        actor_last_name = actor.split()[1]
        Actor.objects.create(first_name=actor_first_name, last_name=actor_last_name)
