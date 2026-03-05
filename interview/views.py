import os
import tempfile
import pdfplumber
from openai import OpenAI
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse

client = OpenAI()

resume_text = ""
questions = []
current_q = 0

def homepage(request):
    return render(request, 'interview/home.html')

def interview_home(request):
    return render(request, 'interview/interview.html')

def group_discussion(request):
    return render(request, 'group_discussion.html')

def ai_friend(request):
    return render(request, 'ai_friend.html')



import pdfplumber

def extract_text_from_pdf(file):
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as temp_file:
        temp_file.write(file.read())
        temp_file_path = temp_file.name

    try:
        text = ""
        with pdfplumber.open(temp_file_path) as pdf:
            for page in pdf.pages:
                text += page.extract_text() or ""
        os.remove(temp_file_path)
        return text.strip()
    except Exception as e:
        print(f"Error during PDF extraction: {e}")
        return ""


@csrf_exempt
def upload_resume(request):
    global resume_text, questions, current_q
    if request.method == 'POST':
        resume_file = request.FILES.get('resume')
        if not resume_file:
            return JsonResponse({"error": "No resume file uploaded"}, status=400)

        resume_text = extract_text_from_pdf(resume_file)
        if not resume_text:
            return JsonResponse({"error": "Resume text extraction failed"}, status=400)

        # Generate questions using OpenAI
        prompt = f"Analyze this resume and generate 5 interview questions:\n\n{resume_text}"
        try:
            response = client.chat.completions.create(
                model="gpt-4",
                messages=[{"role": "user", "content": prompt}]
            )
            result = response.choices[0].message.content
            questions = [q.strip("-•. ") for q in result.strip().split('\n') if q.strip()]
            current_q = 0
        except Exception as e:
            return JsonResponse({"error": f"OpenAI API error: {e}"})

        return render(request, 'interview/interview.html', {"question": questions[0] if questions else "No questions generated."})

    return render(request, 'interview/upload_resume.html')

@csrf_exempt
def ask_question(request):
    if current_q < len(questions):
        return JsonResponse({'question': questions[current_q]})
    return JsonResponse({'question': None})

@csrf_exempt
def submit_answer(request):
    global current_q
    user_answer = request.POST.get('answer', '')

    if current_q >= len(questions):
        return JsonResponse({'feedback': "Interview finished."})

    question = questions[current_q]
    prompt = f"Question: {question}\nAnswer: {user_answer}\nGive constructive feedback and score out of 10."

    try:
        response = client.chat.completions.create(
            model="gpt-4",
            messages=[{"role": "user", "content": prompt}]
        )
        feedback = response.choices[0].message.content
    except Exception as e:
        feedback = f"Error during feedback: {str(e)}"

    current_q += 1
    return JsonResponse({'feedback': feedback})

@csrf_exempt
def submit_interview_answers(request):
    if request.method == 'POST':
        return JsonResponse({"message": "Interview answers submitted successfully!"})
    return JsonResponse({"error": "Invalid request method."}, status=400)
