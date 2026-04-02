from django import forms
from salon.models.beautician import Beautician

class BeauticianForm(forms.ModelForm):
    class Meta:
        model = Beautician
        fields = ['user', 'contact_number', 'address', 'experience', 'specialization']

        widgets = {
            'user': forms.Select(attrs={
                'class': 'form-control'
            }),
            'contact_number': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter contact number'
            }),
            'address': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Enter address',
                'rows': 3
            }),
            'experience': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter years of experience'
            }),
            'specialization': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter specialization (Hair, Skin, Makeup)'
            }),
        }