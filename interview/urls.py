from django.urls import path
from . import views

urlpatterns = [
    path('', views.homepage, name='homepage'),
    path('upload/', views.upload_resume, name='upload_resume'),
    path('interview/', views.interview_home, name='interview_home'),
    path('submit_answers/', views.submit_interview_answers, name='submit_interview_answers'),
    path('discussion/', views.group_discussion, name='group_discussion'),
    path('friend/', views.ai_friend, name='ai_friend'),
    path('submit_interview_answers/', views.submit_interview_answers, name='submit_interview_answers'),
    path('ask_question/', views.ask_question, name='ask_question'),
]
