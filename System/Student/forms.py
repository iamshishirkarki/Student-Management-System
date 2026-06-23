from django import forms
from .models import Student, Parent


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        exclude = ['slug', 'parent']   # we handle parent manually


class ParentForm(forms.ModelForm):
    class Meta:
        model = Parent
        fields = "__all__"