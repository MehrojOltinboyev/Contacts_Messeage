from django import forms
from .models import ContactMessage

class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = [
            'first_name', 'last_name', 'phone', 'email', 'message'
        ]
        labels = {
            'first_name': 'Ism',
            'last_name': 'Familiya',
            'phone': 'Telefon raqam',
            'email': 'Email manzil',
            'message': 'Yuborilgan xabar',
        }
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ism'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': "Familiya"}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+998901234567'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'abc@example.com'}),
            'message': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Xabaringiz...'}),
        }

    def clean_phone(self):
        phone = self.cleaned_data.get('phone', '').strip()
        import re
        if not re.fullmatch(r"\+?\d{9,15}", phone):
            raise forms.ValidationError("Telefon raqam formati noto'g'ri. Masalan: +998901234567")
        return phone