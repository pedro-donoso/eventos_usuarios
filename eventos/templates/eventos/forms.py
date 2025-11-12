from django import forms

from .models import Event


class EventForm(forms.ModelForm):
    date = forms.DateField(
        widget=forms.TextInput(attrs={'placeholder': 'dd/mm/aaaa'}),
        input_formats=['%d/%m/%Y']
    )
    class Meta:
        model = Event
        fields = ['title', 'description', 'date', 'is_private']


