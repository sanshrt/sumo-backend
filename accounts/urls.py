from django.urls import path
from .views import register_user, list_users

urlpatterns = [
    path('register/', register_user, name="register"),
    path('users/', list_users, name="list_users")
]
