
from django.contrib import admin
from django.urls import path
from tourApp import views
urlpatterns = [
    path("",views.index,name="tourApp")
]
