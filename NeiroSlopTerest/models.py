from django.db import models
from django.contrib.auth.models import User


class Pin(models.Model):
    CATEGORY_CHOICES = [
        ("Memes", "Memes"),
        ("Gaming", "Gaming"),
        ("Tech", "Tech"),
        ("Anime", "Anime"),
        ("Cars", "Cars"),
        ("Aesthetic", "Aesthetic"),
        ("Animals", "Animals"),
        ("Art", "Art"),
        ("Music", "Music"),
        ("Nature", "Nature"),
        ("Movies", "Movies"),
        ("Other", "Other"),
    ]

    title = models.CharField(max_length=200)
    description = models.CharField(max_length=300, blank=True)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default="Other")
    image = models.ImageField(upload_to="pins/", blank=True, null=True)
    image_url = models.URLField(blank=True, null=True)
    author = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return self.title