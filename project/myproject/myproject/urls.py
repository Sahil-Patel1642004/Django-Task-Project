from django.contrib import admin
from django.urls import path
from myproject import views
from django.conf import settings
from django.conf.urls.static import static
# from . import views
# for chart 
from .views import chart_view
urlpatterns = [
    path("admin/", admin.site.urls),
    path('', views.index, name='index'),
    # path('index/', views.index, name='index'),
    path('saveinvestor/', views.saveInvestor, name='saveinvestor'),
    path('businesspartner/', views.businesspartner, name='businesspartner'),
    path('savebusinesspartner/', views.saveBusinessPartner, name='savebusinesspartner'),
    path('aboutus/', views.aboutus, name='aboutus'),
    path('contactus/', views.contactus, name='contactus'),
    path('savecontact/', views.saveContact, name='savecontact'),
     path('login/', views.login, name='login'),
    # path('save_login/', views.saveLogin, name='saveLogin'),
    path('signup/', views.signup, name='signup'),
    path('save_signup/', views.saveSignup, name='saveSignup'),
    path('investor/', views.investor, name='investor'),
    path('chart/', chart_view, name='chart'),
    path('sendmail/', views.sendMail, name='sendmail'),
    #  path('send_pitch_email/', views.send_pitch_email, name='send_pitch_email'),
]+static(settings.MEDIA_URL,document_root = settings.MEDIA_ROOT)

