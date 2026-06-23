from django import forms
from .models import DailyRoutine

class RoutineForm(forms.ModelForm):
    class Meta:
        model = DailyRoutine
        fields = '__all__'
        widgets = {
            'start_time': forms.TimeInput(attrs={'type': 'time'}),
            'end_time': forms.TimeInput(attrs={'type': 'time'}),
        }
