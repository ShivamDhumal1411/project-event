from django import forms
from .models import CustomerDetails

class CustomerForm(forms.ModelForm):
    class Meta:
        model = CustomerDetails
        fields = ['name', 'address', 'mobile_number', 'bill_amount', 'email_id']
