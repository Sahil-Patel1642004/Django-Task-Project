from django.contrib import admin
from serviceapp.models import InvestorUser,BusinessPartnerForm
# Register your models here.
# from serviceapp.models import contact
# class ContactAdmin(admin.ModelAdmin):
#     list_fields =('name', 'email','msg')

# admin.site.register(contact,ContactAdmin)

class PurposleProfile(admin.ModelAdmin):
    list_display = ('name','location','email','min_invest','max_invest')

admin.site.register(InvestorUser,PurposleProfile)
admin.site.register(BusinessPartnerForm)
