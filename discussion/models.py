from django.db import models
from django.contrib.auth.models import User

class DiscussionSession(models.Model):
    topic = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.topic

class Participant(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    session = models.ForeignKey(DiscussionSession, on_delete=models.CASCADE)
    original_text = models.TextField(blank=True, null=True)
    response_text = models.TextField(blank=True, null=True)
    score = models.IntegerField(default=0)
    feedback = models.TextField(blank=True, null=True)
    audio_response = models.FileField(upload_to='discussion_audio/', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

class Meta:
    unique_together = ('user', 'session')


    def __str__(self):
        return f"{self.user.username} - {self.session.topic}"
