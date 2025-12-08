from django import forms
from .models import Contact

class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields= ('name','email')
        widgets = {
            'name':forms.TextInput(attrs={
                'class':'input input-bordered w-full',
                'placeholder' : 'Enter name...'
            }),
            'email':forms.EmailInput(attrs={
                'class':'input input-bordered w-full mb-2',
                'placeholder' : 'Email adress...'
            })
            
        }