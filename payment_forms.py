from django import forms
from salon.models.payment import Payment  

class PaymentForm(forms.ModelForm):
    class Meta:
        model = Payment
        fields = [
            'amount',
            'payment_method',
            'payment_status',
        ]
        widgets = {
    

            'amount': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter amount'
            }),

            'payment_method': forms.Select(attrs={
                'class': 'form-control'
            }),

            'payment_status': forms.Select(attrs={
                'class': 'form-control'
            }),
        }