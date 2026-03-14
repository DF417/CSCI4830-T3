from django import forms
from .models import Tasks

class TaskForm(forms.ModelForm):  # TODO: improve form look
    class Meta:
        model = Tasks
        fields = ['name', 'effort', 'estimated_duration', 'importance', 'due_date', 'due_time']
        # css
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control', 
                'placeholder': 'Enter task name',
            }),
            'effort': forms.NumberInput(attrs={
                'min': 1, 'max': 10,
                'placeholder': '1-10',
            }),
            'estimated_duration': forms.TextInput(attrs={   # TODO: change to 2 inputs for h/m
                'class': 'form-control', 
                # 'placeholder': 'HH:MM:SS', # unused, default 1hr
            }),
            'due_date': forms.DateInput(attrs={
                'type': 'date'
            }),
            'due_time': forms.TimeInput(attrs={
                'type': 'time'
            }),
        }