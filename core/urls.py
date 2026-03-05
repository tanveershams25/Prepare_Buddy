# core/urls.py
from django.urls import path,include
from . import views
from django.contrib import admin

urlpatterns = [
    path('', views.home, name='home'),
    path('admin/', admin.site.urls),
    path('', include('interview.urls')),
    path('result/', views.show_result, name='show_result'),
]
