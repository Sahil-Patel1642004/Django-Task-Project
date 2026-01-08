from rest_framework import serializers

from medicalApp.models  import Company,Medicean,MedicalDetails,Employee,Bill,Customer,EmployeeSalary,CustomerRequests,BillDetails,CompanyBank,CompanyAccount,EmployeeBank

class CompanySerializer(serializers.ModelSerializer):
    class Meta:
        model=Company
        fields="__all__"

class CompanyBankSerializer(serializers.ModelSerializer):
    class Meta:
        model=CompanyBank
        fields="__all__"