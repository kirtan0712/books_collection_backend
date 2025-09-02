# books/views.py

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from .models import Book
from .serializers import BookSerializer

class BookListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        # --- CHANGE ---
        # Instead of getting all books, filter to get only the books
        # owned by the currently authenticated user.
        books = Book.objects.filter(user=request.user)
        # --- END OF CHANGE ---
        serializer = BookSerializer(books, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = BookSerializer(data=request.data)
        if serializer.is_valid():
            # --- CHANGE ---
            # When saving, automatically assign the current user as the owner.
            serializer.save(user=request.user)
            # --- END OF CHANGE ---
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class BookDetailView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, pk, request): # <-- Add request here
        try:
            # --- CRITICAL SECURITY CHANGE ---
            # Fetch the object only if the primary key (pk) matches AND
            # the owner is the currently logged-in user.
            return Book.objects.get(pk=pk, user=request.user)
            # --- END OF CHANGE ---
        except Book.DoesNotExist:
            return None

    def get(self, request, pk):
        book = self.get_object(pk, request) # <-- Pass request here
        if not book:
            return Response({'error': 'Not Found'}, status=404)
        serializer = BookSerializer(book)
        return Response(serializer.data)

    def put(self, request, pk):
        book = self.get_object(pk, request) # <-- Pass request here
        if not book:
            return Response({'error': 'Not Found'}, status=404)
        serializer = BookSerializer(book, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)

    def delete(self, request, pk):
        book = self.get_object(pk, request) # <-- Pass request here
        if not book:
            return Response({'error': 'Not Found'}, status=404)
        book.delete()
        return Response({'msg': 'Book has been deleted successfully.'})