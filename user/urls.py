from django.urls import path
from .views import UserRegistration, UserLogin, UserLogout, UserProfileView

urlpatterns = [
    path('register/', UserRegistration.as_view(), name='user-register'),
    path('login/', UserLogin.as_view(), name='user-login'),
    path('logout/', UserLogout.as_view(), name='user-logout'),
    path('profile/', UserProfileView.as_view(), name='user-profile'),

  ]
