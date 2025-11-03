from .models import signin, upload
from django import forms


class signinform(forms.ModelForm):
    class Meta:
        model = signin
        fields = ['Email_address_or_phone_number', 'Password']

        widgets = {
            'Password': forms.PasswordInput(), 
            
        }
        
       
class uploadform(forms.ModelForm):
    class Meta:
        model = upload
        fields = ['Upload_your_image']
