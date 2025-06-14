from django.urls import path
from . import views
from django.contrib.auth import views as auth_views
from django.contrib.auth.views import LogoutView
urlpatterns = [
    path('', views.home, name='home'),
    path('update/<int:pk>/', views.update_task, name='update'),
    path('delete/<int:pk>/', views.delete_task, name='delete'),
    path('accounts/login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),

    path('logout/', views.custom_logout_view, name='logout'), 
    path('register/', views.register_view, name='register'),
]
