# from django.shortcuts import render
from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework.generics import get_object_or_404
from medicalApp.models  import Company,Medicean,MedicalDetails,Employee,Bill,Customer,EmployeeSalary,CustomerRequests,BillDetails,CompanyBank,CompanyAccount,EmployeeBank
from medicalApp.serializers import CompanyBankSerializer, CompanySerializer
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework.permissions import IsAuthenticated

# Create your views here.
class CompanyViewSet(viewsets.ViewSet):
    authentication_classes = [JWTAuthentication]
    permission_classes=[IsAuthenticated] 
    def list(self,request):
        company=Company.objects.all()
        serializer=CompanySerializer(company,many=True,context={"request":request}) 
        response_dict={"error":False,"massage":"All company list data","data":serializer.data}
        return Response(response_dict)
    def create(self,request):
        try:
            serializer=CompanySerializer(data=request.data,context={"request":request})
            serializer.is_valid(raise_exception=True)
            serializer.save()
            dict_response={"error":False,"massage":"company data save successfully"}
        except:
            dict_response={"error":True,"massage":"Error occurred while saving company data"}
        return Response(dict_response)
    def update(self,request,pk=None):
        try:
            queryset=Company.objects.all()
            company= get_object_or_404(queryset,pk=pk)
            serializer=CompanySerializer(company,data=request.data,context={"request":request})
            serializer.is_valid(raise_exception=True)
            serializer.save()
            dict_response={"error":False,"massage":"company data update successfully"}

        except:
            dict_response={"error":True,"massage":"Error occurred while update company data"}
        return Response(dict_response)
    

class CompanyBankViewSet(viewsets.ViewSet):
    authentication_classes = [JWTAuthentication]
    permission_classes=[IsAuthenticated] 

    def create(self,request):
        try:
            serializer=CompanyBankSerializer(data=request.data,context={"request":request})
            serializer.is_valid(raise_exception=True)
            serializer.save()
            dict_response={"error":False,"massage":"companyBank data save successfully"}
        except:
            dict_response={"error":True,"massage":"Error occurred while saving companyBank data"}
        return Response(dict_response)

company_list=CompanyViewSet.as_view({"get":"list"})
company_create=CompanyViewSet.as_view({"post":"create"})
company_update=CompanyViewSet.as_view({"put":"update"})
# company_bank_create=CompanyBankViewSet.as_view({"post":"create"})