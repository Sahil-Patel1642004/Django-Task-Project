from django.contrib import admin
from medicalApp.models import Company,Medicean,MedicalDetails,Employee,Bill,Customer,EmployeeSalary,CustomerRequests,BillDetails,CompanyBank,CompanyAccount,EmployeeBank
# Register your models here.

admin.site.register(Company)
admin.site.register(Medicean)
admin.site.register(MedicalDetails)
admin.site.register(Employee)
admin.site.register(Customer)
admin.site.register(Bill)
admin.site.register(EmployeeSalary)
admin.site.register(BillDetails)
admin.site.register(CustomerRequests)
admin.site.register(CompanyAccount)
admin.site.register(CompanyBank)
admin.site.register(EmployeeBank)