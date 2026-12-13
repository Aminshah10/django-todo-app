from django import forms
from django.forms import ModelForm

from .models import Task


class CreateTaskForm(forms.Form):
    title = forms.CharField(max_length=100)
    description = forms.CharField()
    is_done = forms.BooleanField(required=False)

    deadline = forms.SplitDateTimeField(
        required=False,
        widget=forms.SplitDateTimeWidget(
            date_attrs={"type": "date"},
            time_attrs={"type": "time"},
        )
    )
    

class UpdateTaskForm(ModelForm):
    deadline = forms.SplitDateTimeField(
        required=False,
        widget=forms.SplitDateTimeWidget(
            date_attrs={"type": "date"},
            time_attrs={"type": "time"},
        )
    )

    class Meta:
        model = Task
        fields = ["title", "description", "is_done", "deadline"]  # noqa: RUF012
    