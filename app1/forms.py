from django import forms
from .models import Contact

class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = '__all__'

    # def clean_phone(self):
    #     phone = self.cleaned_data.get('phone')
    #     if not phone.isdigit():
    #         raise forms.ValidationError("Phone must contain only numbers")
    #     return phone
    def clean_phone(self):
        phone = self.cleaned_data.get('phone')

    # Check if phone starts with + (optional) and rest are digits
        if phone.startswith('+'):
         if not phone[1:].isdigit():
            raise forms.ValidationError("Phone must contain only numbers after '+'")
        else:
         if not phone.isdigit():
            raise forms.ValidationError("Phone must contain only numbers")

        return phone