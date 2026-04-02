from django import forms
from salon.models.customer import Customer

class CustomerForm(forms.ModelForm):
    Email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={'placeholder': 'Email'}))

    class Meta:
        model = Customer
        fields = ['Name', 'Phone', 'Address', 'Gender', 'Age', 'Email']
        widgets = {
            'Name': forms.TextInput(attrs={'placeholder': 'Full Name'}),
            'Phone': forms.TextInput(attrs={'placeholder': 'Phone Number'}),
            'Address': forms.TextInput(attrs={'placeholder': 'Address'}),
            'Gender': forms.TextInput(attrs={'placeholder': 'Gender'}),
            'Age': forms.NumberInput(attrs={'placeholder': 'Age'}),
        }
