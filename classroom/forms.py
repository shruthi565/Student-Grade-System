from django import forms
from .models import Student, Mark

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name', 'grade', 'teacher']


class MarkForm(forms.ModelForm):
    class Meta:
        model = Mark
        fields = ['subject', 'score']

from django.forms import inlineformset_factory

MarkFormSet = inlineformset_factory(
    Student,
    Mark,
    form=MarkForm,
    extra=3,
    can_delete=False
)