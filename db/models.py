from django.db import models


class Genre(models.Model):
    name_of_the_genre = models.CharField(max_length=255)


class Actor(models.Model):
    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=255)
