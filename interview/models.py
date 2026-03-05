from django.db import models
from django.utils import timezone  # Make sure to import this

class Resume(models.Model):
    file = models.FileField(upload_to="resumes/")
    created_at = models.DateTimeField(auto_now_add=True)

class Answer(models.Model):
    resume = models.ForeignKey(Resume, on_delete=models.CASCADE)
    question = models.TextField()
    answer_text = models.TextField()
    score = models.IntegerField(default=0)  # ✅ Fixed: removed 'exit'
    feedback = models.TextField(blank=True)
    model_answer = models.TextField(blank=True)
    model_audio = models.FileField(upload_to="model_audio/", null=True, blank=True)
    created_at = models.DateTimeField(default=timezone.now)
