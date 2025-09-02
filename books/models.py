from django.db import models
from django.conf import settings

class Book(models.Model):
    title = models.CharField(max_length=100)
    author = models.CharField(max_length=100)
    published_date = models.DateField()

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,  # This points to the active user model (Django's default in your case)
        on_delete=models.CASCADE,  # This deletes a user's books if their account is deleted
        related_name='books'       # An optional, but good, name for the reverse relationship
    )

    def __str__(self):
        return self.title
