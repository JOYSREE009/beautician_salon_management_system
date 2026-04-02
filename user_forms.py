from django import forms
from salon.models import User

class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ["name", "email"]

        widgets = {
            'Name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter full name'
            }
            ),

            'Email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter email address'
            }
            ),

            'Phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter phone number'
            }
            ),

            'Role': forms.Select(attrs={
                'class': 'form-select'
            }
            ),
        }
