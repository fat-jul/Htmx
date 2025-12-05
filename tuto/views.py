from django.shortcuts import render
from .models import Contact

def home_view(request):
    contacts = Contact.objects.all()
    
    context={
        'contacts':contacts,
    }
    return render(request, 'tuto/index.html', context)
