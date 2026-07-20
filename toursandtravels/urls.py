from django.urls import path
from . import views

urlpatterns = [
    path('createuser/', views.CreateUser, name='createuser'),
    path('login/', views.GetLoginPage, name='login'),
    path('loginuser/', views.LoginUser, name='loginuser'),
    path('', views.HomePage, name='home'),
    path('about/', views.AboutPage, name='about'),
    path('services/', views.ServicesPage, name='services'),
    path('contact/', views.ContactPage, name='contact'),
    path('vehicles/', views.VehiclesPage, name='vehicles'),
    path('register/', views.GetCreateUserPage, name='register'),
    path('logout/', views.LogoutUser, name='logout'),
    path('profile/', views.MyProfilePage, name='profile'),
    path('mybookings/', views.MyBookingsPage, name='mybookings'),
]
