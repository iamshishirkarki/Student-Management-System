from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings
from django.core.mail import send_mail
from django.utils import timezone
from django.utils.crypto import get_random_string

# Create your models here.
class CustomUser(AbstractUser):
    username= models.CharField(max_length=100, unique= True)
    email= models.EmailField(max_length= 150, unique= True)
    last_name= models.CharField(max_length=30, blank= True)
    date_joined_date= models.DateTimeField(auto_now_add= True)

    is_authorized= models.BooleanField(default= False)
    
    is_student= models.BooleanField(default= False)
    is_admin= models.BooleanField(default= False)
    is_teacher= models.BooleanField(default= False)

    #NO NEED TO DO THIS Because AbstractUser already has: groups AND user_permissions
    # So you should NOT redefine them.
    
    # group= models.ManyToManyField(
    #     'auth.Group',
    #     related_name= 'custom_users',
    #     blank= True
    # )

    # user_permission = models.ManyToManyField(
    #     'auth.Permission',
    #     related_name= 'custom_user_permissions',
    #     blank= True
    # )

    def __str__(self):
        return self.username

def generate_token():
    return get_random_string(32)
    
class PasswordResetRequest(models.Model):
    user= models.ForeignKey('CustomUser', on_delete= models.CASCADE)
    email= models.EmailField(max_length=150)

    token= models.CharField(max_length=32, default= generate_token, editable= False, unique= True)
    created_at= models.DateTimeField(auto_now_add= True)
    TOKEN_VALIDITY_PERIOD= timezone.timedelta(minutes=60)

    def is_valid(self):
        expiry_time = self.created_at + self.TOKEN_VALIDITY_PERIOD# wg= 11:00+ 60 min= 12:00
        return timezone.now() <= expiry_time #checks if exipry time(12:00) is greater than current time(amybe when link is open if 12:01 then return false)
        
    def send_reset_email(self):
        reset_link= f"http://localhost:8000/reset-password/{self.token}/"
        send_mail(
            'password Reset Request', #subject
            f'Click the following link to reset your password: {reset_link}', #body
            settings.DEFAULT_FROM_EMAIL, # From
            [self.email], #To
            fail_silently= False, #If email sending fails, raise an error.
        )