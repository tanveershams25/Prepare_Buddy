from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse
from .models import DiscussionSession, Participant
from .forms import ResponseForm
from django.conf import settings
import openai, re, os
from gtts import gTTS
from django.core.files.base import ContentFile

openai.api_key = settings.OPENAI_API_KEY

def discussion_home(request):
    sessions = DiscussionSession.objects.all()
    return render(request, 'discussion/home.html', {'sessions': sessions})

def start_discussion(request, session_id):
    session = get_object_or_404(DiscussionSession, id=session_id)
    
    if request.method == 'POST':
        form = ResponseForm(request.POST)
        if form.is_valid():
            original_text = form.cleaned_data['response_text']

            # AI Enhancement
            improve_prompt = f"Improve this response for a group discussion:\n\n'{original_text}'"
            score_prompt = f"Rate the response below from 1-10 for grammar, relevance and clarity. Provide feedback too:\n\n'{original_text}'"

            try:
                improve_res = openai.ChatCompletion.create(
                    model="gpt-3.5-turbo",
                    messages=[{"role": "user", "content": improve_prompt}],
                )
                improved_text = improve_res.choices[0].message.content.strip()
            except:
                improved_text = original_text

            try:
                score_res = openai.ChatCompletion.create(
                    model="gpt-3.5-turbo",
                    messages=[{"role": "user", "content": score_prompt}],
                )
                score_feedback = score_res.choices[0].message.content.strip()
                score_match = re.search(r'(\d+(?:\.\d+)?)/?10', score_feedback)
                score_val = float(score_match.group(1)) if score_match else 5
                feedback_match = re.search(r'Feedback[:\-]?\s*(.*)', score_feedback, re.IGNORECASE)
                feedback_text = feedback_match.group(1).strip() if feedback_match else "No feedback found."
            except:
                score_val = 5
                feedback_text = "Feedback unavailable."

                participants = Participant.objects.filter(user=request.user, session=session)
                if participants.exists():
                    participant = participants.first()
                else:
                    participant = Participant.objects.create(user=request.user, session=session)



            # Text-to-speech (gTTS)
            try:
                tts = gTTS(text=improved_text)
                filename = f"{request.user.username}_{session_id}.mp3"
                path = f"media/tts/{filename}"
                tts.save(path)
                with open(path, 'rb') as audio_file:
                    participant.audio_response.save(filename, ContentFile(audio_file.read()))
            except:
                pass

            participant.save()
            return redirect('start_discussion', session_id=session_id)

    else:
        form = ResponseForm()

    participants = Participant.objects.filter(session=session).order_by('-created_at')
    return render(request, 'discussion/start.html', {
        'session': session,
        'form': form,
        'participants': participants
    })
def submit_response(request):
    # Example logic
    if request.method == 'POST':
        user_answer = request.POST.get('answer')
        # Do something with the answer
        return JsonResponse({'message': 'Response received successfully'})
    return JsonResponse({'error': 'Invalid request'}, status=400)

def leaderboard(request):
    participants = Participant.objects.order_by('-score')[:10]
    return render(request, 'discussion/leaderboard.html', {'participants': participants})
