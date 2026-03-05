from django import forms
from .models import Resume, Answer

class ResumeForm(forms.ModelForm):
    class Meta:
        model = Resume
        fields = ['file']

class AnswerForm(forms.ModelForm):
    class Meta:
        model = Answer
        fields = ['answer_text']
        widgets = {'answer_text': forms.Textarea(attrs={'id':'id_answer_text'})}
