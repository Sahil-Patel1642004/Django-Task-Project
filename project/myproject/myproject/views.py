from django.http import HttpResponse
from serviceapp.models import ContactForm
from serviceapp.models import LoginForm
from serviceapp.models import SignupForm
from serviceapp.models import InvestorForm
from serviceapp.models import BusinessPartnerForm
from serviceapp.models import InvestorUser
from django.shortcuts import render, redirect
# for mail
from django.core.mail import send_mail
# from django.http import JsonResponse

# for chart create 
from django.http import JsonResponse
import json
from django.db.models import Count
from django.db.models.functions import Coalesce
# for chart create 
def chart_view(request):
    # Dummy data for demonstration
    investor_count = InvestorForm.objects.aggregate(count=Coalesce(Count('id'), 0))['count']
    partner_count = BusinessPartnerForm.objects.aggregate(count=Coalesce(Count('id'), 0))['count']
    data = {
        'labels': ['Investors', 'Business Partners'],
        'values': [investor_count, partner_count]
    }
    return render(request, 'chart.html', {'data': json.dumps(data)})


def index(request):
# for mail send 
    
    business_partner_data = BusinessPartnerForm.objects.all()
    investor_data = InvestorForm.objects.all()
    return render(request, 'index.html', {"business_partner_data":business_partner_data, "investor_data":investor_data})


def saveInvestor(request):
    if request.method == 'POST':
        print("Inside a invderstor fun---------------")
        i_name = request.POST.get('i_name')
        i_email = request.POST.get('i_email')
        i_phone = request.POST.get('i_phone')
        gender = request.POST.get('gender')
        selectBusiness = request.POST.get('selectBusiness')
        i_city = request.POST.get('i_city')
        minimum_invest = request.POST.get('minimum_invest')
        maximum_invest = request.POST.get('maximum_invest')
        if 'image' in request.FILES:
            demo_image = request.FILES["image"]
            print(demo_image,"!!!!!!!!!!!!!!!!")
        else:
            demo_image = None
            print("no demo image!!!!!!!!!!!!!!!!!111")
        save_investor = InvestorForm(i_name=i_name, i_email=i_email, i_phone=i_phone, gender=gender,
                                    selectBusiness=selectBusiness, i_city=i_city, minimum_invest=minimum_invest,maximum_invest=maximum_invest,image=demo_image)
        save_investor.save()
        print("!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")
        investor_data = InvestorForm.objects.all()
        print("investor_data", investor_data)
        print("@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@")
    return redirect("index")

def saveBusinessPartner(request):
    if request.method == 'POST':
        f_name = request.POST.get('f_name')
        b_name = request.POST.get('b_name')
        b_type = request.POST.get('b_type')
        b_email = request.POST.get('b_email')
        b_phone = request.POST.get('b_phone')
        gender = request.POST.get('gender')
        b_city = request.POST.get('b_city')
        partnership = request.POST.get('partnership')
        if 'image' in request.FILES:
            demo_image = request.FILES["image"]
            print(demo_image,"!!!!!!!!!!!!!!!!")
        else:
            demo_image = None
            print("no demo image!!!!!!!!!!!!!!!!!111")
        save_partner = BusinessPartnerForm(f_name=f_name, b_name=b_name, b_type=b_type, b_email=b_email,b_phone=b_phone, gender=gender, b_city=b_city, partnership=partnership, image=demo_image)
        save_partner.save()
        partner_data = BusinessPartnerForm.objects.all()
        print(partner_data,"partner_data---------------")
    return redirect("index")

def businesspartner(request):
    return render(request, 'demo_business_partner_form.html')

def aboutus(request):
    return render(request, 'aboutUs.html')

def contactus(request):
    return render(request, 'contactUs.html')

def saveContact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        msg = request.POST.get('msg')
        save_contact = ContactForm(name=name, email=email, msg=msg)
        save_contact.save()
    return render(request, 'contactUs.html', {'contact': 'http://127.0.0.1:8000/contactUs.html/'})

def investor(request):
    return render(request, 'demo_investor_form.html')

def login(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        # Create a new instance of LoginForm and save it to the database;
        # PRgnwjf
        login_name = SignupForm.objects.filter(b_fname=name)
        print("==========", login_name)
        if not login_name:
            error = "Name is not Valid!!!!!!"
            return render(request, 'login.html', {"error": error})
        
        login_email = SignupForm.objects.filter(b_email=email)
        if not login_email:
            error = "Email id is not Valid!!!!!!"
            return render(request, 'login.html', {"error": error})
        else:
            return redirect('index')
    return render(request, 'login.html')
def signup(request):
    # Your signup view logic here
    return render(request, 'signup.html')


# def index(request):
#     """
#     Renders the index page.
#     """
#     user_data = SignupForm.objects.all()
#     print(user_data,"!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")
#     return render(request, 'index.html')

def saveLogin(request):
    """
    Handles form submission for the login form.
    Retrieves the form data, creates an instance of LoginForm, and saves it to the database.
    Redirects to the index page after successful login.
    """
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        # Create a new instance of LoginForm and save it to the database
        login_data = LoginForm(name=name, email=email)
        login_data.save()
        # Redirect to the index page after successful login
        return redirect('index')

def saveSignup(request):
    if request.method == 'POST':
        # Extract data from the POST request
        b_fname = request.POST.get('b_fname')
        b_email = request.POST.get('b_email')
        b_phone = request.POST.get('b_phone')
        b_city = request.POST.get('b_city')
        print(b_fname,"b_fname")
        print(b_email,"b_email")
        print(b_phone,"b_phone")
        print(b_city,"b_city")
        # Create a new instance of SignupForm model and save it to the database
        signup_data = SignupForm(b_fname=b_fname, b_email=b_email, b_phone=b_phone, b_city=b_city)
        print("signup_data", signup_data)
        signup_data.save()
        return redirect( 'index')
    
    else:
        print("Not inside if!!!!!!!!!!!!!!!!!!!!!1")
    # If the request method is not POST or form submission failed, render the same page
    return redirect("index")

def sendMail(request):
    # Your signup view logic here
 send_mail(
        'Testing mail',
        'hi successfully sent mail',
        'zeeljhose@gmail.com',
       ['sahil901619@gmail.com'],
       fail_silently=False, 
    )
 return render(request, 'sendmail.html')