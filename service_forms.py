from django import forms
from salon.models.service import Service

class ServiceForm(forms.ModelForm):

    class Meta:
        model = Service
        fields = ['ServiceName', 'Price', 'Category', 'Image']

        widgets = {
            'ServiceName': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter service name'
            }),

            'Price': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter price'
            }),

            'Category': forms.Select(attrs={
                'class': 'form-control'
            }),

            'Image': forms.FileInput(attrs={
                'class': 'form-control'
            }),
        }