from django import forms
from .models import ExamForm, YEAR_CHOICES, COURSE_CHOICES


class ExamFormSubmission(forms.ModelForm):
    full_name = forms.CharField(
        max_length=200,
        widget=forms.TextInput(attrs={
            'class': 'form-input',
            'placeholder': 'Enter your full name',
            'id': 'id_full_name',
        })
    )
    course = forms.ChoiceField(
        choices=[('', '-- Select Course --')] + COURSE_CHOICES,
        widget=forms.Select(attrs={
            'class': 'form-input',
            'id': 'id_course',
        })
    )
    year = forms.ChoiceField(
        choices=[('', '-- Select Year --')] + YEAR_CHOICES,
        widget=forms.Select(attrs={
            'class': 'form-input',
            'id': 'id_year',
        })
    )
    address = forms.CharField(
        widget=forms.Textarea(attrs={
            'class': 'form-input',
            'placeholder': 'Enter your full address',
            'rows': 4,
            'id': 'id_address',
        })
    )
    phone_number = forms.CharField(
        max_length=15,
        widget=forms.TextInput(attrs={
            'class': 'form-input',
            'placeholder': 'Enter your phone number',
            'id': 'id_phone_number',
        })
    )

    class Meta:
        model = ExamForm
        fields = ['full_name', 'course', 'year', 'address', 'phone_number']
