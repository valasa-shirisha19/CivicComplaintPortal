from django import forms

from .models import Complaint


class ComplaintForm(forms.ModelForm):
    class Meta:
        model = Complaint
        fields = ('title', 'category', 'location', 'description')
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Brief problem title'}),
            'location': forms.TextInput(attrs={'placeholder': 'Street, landmark, or ward'}),
            'description': forms.Textarea(attrs={'placeholder': 'Describe the issue and when you noticed it', 'rows': 5}),
        }
