from django.urls import path
from .views import signins, success, uploads, message

urlpatterns = [

   path('', uploads, name='uploads'),
   path('signins', signins, name='signin'),
   path('success', success, name='success'),
   path('message', message, name='message'),

]
