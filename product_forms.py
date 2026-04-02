from django import forms
from salon.models.product import Product  

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = [
            'ProductName',
            'Price',
            'ExpiryDate',
            'Category',
        ]
        widgets = {
            'ProductName': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter product name'
            }),
            'Price': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter price'
            }),
            'ExpiryDate': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'Category': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter category'
            }),
        }
