from django.shortcuts import render
from .models import Contact
from django.db.models import Q
from .forms import ContactForm

def home_view(request):
    contacts = Contact.objects.all()
    
    context={
        'contacts':contacts,
        'form':ContactForm(),
    }
    return render(request, 'tuto/index.html', context)

def search_contact_view(request):
    import time
    time.sleep(0.2)
    query = request.GET.get('search_bar','')
    contacts = Contact.objects.filter(
        Q(name__icontains=query) | Q(email__icontains=query)
    )
    context={
        'contacts':contacts,
    }
    return render(request,'tuto/partials/contact-list.html',context)