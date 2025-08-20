from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/users/', include('user.urls')),  # Routes /api/users/register, /login, /logout
    path('api/books/', include('books.urls')),
]
