from rest_framework import serializers
from .models import Book

class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = ['id', 'title', 'author', 'published_date', 'user']
        # We make the 'user' field read-only. The server will set this field, not the client.
        read_only_fields = ['user']