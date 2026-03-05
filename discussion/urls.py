from django.urls import path
from . import views

urlpatterns = [
    path('', views.discussion_home, name='discussion_home'),  # ✅ home route
    path('start/<int:session_id>/', views.start_discussion, name='start_discussion'),
    path('submit_response/', views.submit_response, name='submit_response'),
    path('leaderboard/', views.leaderboard, name='leaderboard'),
]
