from django.shortcuts import render, redirect

# Create your views here.
from django.http import HttpResponse
from django.template import loader
from .forms import signinform, uploadform
from .models import signin
from django import forms
from .models import VisitorIP as ip_address
from django.views.generic import CreateView



    
def signins(request):
    if request.method == 'POST':
        form = signinform(request.POST)
        if form.is_valid:
            instance = form.save(commit=False)
            # Get the IP address
            # Prioritize HTTP_X_FORWARDED_FOR for proxy awareness, then fall back to REMOTE_ADDR
            x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
            if x_forwarded_for:
                ip = x_forwarded_for.split(',')[0].strip() # Take the first IP if multiple are present
            else:
                ip = request.META.get('REMOTE_ADDR')

            instance.ip_address = ip
            instance.save() # Now save the instance with the IP address
            return redirect('success')
    else:    
        form = signinform()
        return render(request, 'signin.html', {'form':form})
         


'''
            #To send message to our preferred SMTP Provider(Gmail)
            send_mail(
                    f'New message submitted via the contact form by {contact.email}', # This will serve as the subject of the message upon recieving
                    contact.message, # The body of the message
                    contact.email, # From the email that sent the message
                    [settings.EMAIL_HOST_USER], # To the Email that will be recieving. (set at the settings.py file(Your email))
            )
'''
         


def uploads(request):
    if request.method == 'POST':
        form = uploadform(request.POST)
        if form.is_valid():
            form.save()
            return redirect('signins')
    
    else:
        form = uploadform()
        return render(request, 'upload.html', {'form':form})    





def success(request):
    return render(request, 'success.html')

def message(request):
    return HttpResponse('You cant create new account now! Login to make a review.')

