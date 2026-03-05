from django import forms

class ResponseForm(forms.Form):
    response_text = forms.CharField(widget=forms.Textarea(attrs={'rows': 4, 'cols': 40}), label='Your Answer')
