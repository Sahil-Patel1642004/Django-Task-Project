from django.db import models
# models.py



class Partner(models.Model):
    f_name = models.CharField(max_length=100)
    email = models.EmailField()
    # Other fields...

    def __str__(self):
        return self.f_name  # Or whatever field you want to display

class InvestorUser(models.Model):
    
    name=models.CharField(max_length=10)
    location=models.CharField(max_length=10)
    email=models.EmailField(max_length=10)
    min_invest=models.CharField(max_length=10)
    max_invest=models.CharField(max_length=10)
    
class ContactForm(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(max_length=100)
    msg = models.TextField(max_length=100)
# Create your models here.
# login
class LoginForm(models.Model):
    name = models.CharField(max_length=20)
    email = models.EmailField(max_length=20)
# login
class SignupForm(models.Model):
    b_fname = models.CharField(max_length=20)
    b_email = models.EmailField(max_length=20)
    b_phone = models.CharField(max_length=10)
    b_city = models.CharField(max_length=10)
    # msg=models.TextField()
GENDER_CHOICES = [
        ('male', 'male'),
        ('female', 'female'),
        ('other', 'other'),
    ]


# investor 
class InvestorForm(models.Model):
    i_name = models.CharField(max_length=20)
    i_email = models.EmailField(max_length=20)
    i_phone = models.CharField(max_length=10)
    gender = models.CharField(max_length=1)
    selectBusiness = models.CharField(max_length=10)
    i_city = models.CharField(max_length=10)
    minimum_invest = models.CharField(max_length=10)
    maximum_invest = models.CharField(max_length=10)
    image = models.ImageField(upload_to='Investor/%d%m%y', default="")

class BusinessPartnerForm(models.Model):
    f_name = models.CharField(max_length=20)
    b_name = models.CharField(max_length=20)
    b_type = models.CharField(max_length=20)
    b_email = models.EmailField(max_length=20)
    b_phone = models.CharField(max_length=10)
    gender = models.CharField(max_length=1)
    b_city = models.CharField(max_length=10)
    partnership = models.CharField(max_length=10)
    image = models.ImageField(upload_to="BusinessPartner/%d%m%y", default="")
