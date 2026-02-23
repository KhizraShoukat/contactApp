from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from .models import Contact
from .forms import ContactForm
from django.contrib import messages

# List + Search

def contact_list(request):
    query = request.GET.get('q')
    contacts = Contact.objects.all()  # <-- this ignores the search
    if query:
        contacts = Contact.objects.filter(first_Name__icontains=query)
    return render(request, 'contact_list.html', {'contacts': contacts, 'query': query})


# Add Contact
def add_contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Contact Added Successfully!")
            return redirect('contact_list')
    else:
        form = ContactForm()
    
    return render(request, 'contact_form.html', {'form': form})


# Edit Contact
def edit_contact(request, pk):
    contact = get_object_or_404(Contact, pk=pk)
    
    if request.method == "POST":
        form = ContactForm(request.POST, instance=contact)
        if form.is_valid():
            form.save()
            messages.success(request, "Contact Updated Successfully!")
            return redirect('contact_list')
    else:
        form = ContactForm(instance=contact)
    
    return render(request, 'contact_form.html', {'form': form})


# Delete Contact
def delete_contact(request, pk):
    contact = get_object_or_404(Contact, pk=pk)
    contact.delete()
    messages.success(request, "Contact Deleted Successfully!")
    return redirect('contact_list')