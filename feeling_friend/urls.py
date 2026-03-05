from django.urls import path
from . import views

urlpatterns = [
    path('', views.friend_home, name='friend_home'),
]
