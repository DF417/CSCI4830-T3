from django import forms
from .models import Tasks

class TaskForm(forms.ModelForm):
    class Meta:
        model = Tasks
        fields = ['id', 'name', 'effort', 'due_date', 'due_time']
        # css
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control', 
                'placeholder': 'Enter task name',
            }),
            'effort': forms.NumberInput(attrs={
                'min': 0, 'max': 10,
                'placeholder': '1-10',
            }),
            'due_date': forms.DateInput(attrs={
                'type': 'date'
            }),
            'due_time': forms.TimeInput(attrs={
                'type': 'time'
            }),
        }