from django import forms
from .models import Submission

class SubmissionForm(forms.ModelForm):
    class Meta:
        model = Submission
        fields = ['file']

class ReviewForm(forms.ModelForm):
    class Meta:
        model = Submission
        fields = ['marks', 'feedback']