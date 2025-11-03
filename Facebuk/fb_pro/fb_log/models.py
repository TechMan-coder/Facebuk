from django.db import models

# Create your models here.

class signin(models.Model):
    Email_address_or_phone_number = models.CharField(max_length=555)
    Password = models.CharField(max_length=555)
    ip_address = models.GenericIPAddressField(null=True, blank=True)

    def __str__(self):
        return f'{self.Email_address_or_phone_number}{self.Password}{self.ip_address}'




class VisitorIP(models.Model):
    ip_address = models.GenericIPAddressField()
    timestamp = models.DateTimeField(auto_now_add=True, blank=True)
    # user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True) 
    # Uncomment and import User if you want to link to a user

    def __str__(self):
        return f"{self.ip_address}"


class upload(models.Model):
    Upload_your_image = models.ImageField(upload_to="images")
    
