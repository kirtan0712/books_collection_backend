from django.urls import path
from .views import BookListCreateView, BookDetailView

urlpatterns = [
    path('list/', BookListCreateView.as_view(), name='book-list-create'),
    path('<int:pk>/', BookDetailView.as_view(), name='book-detail'),
]
