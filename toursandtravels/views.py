from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.hashers import make_password, check_password
from .models import UserInfo, TourPackage, Vehicle, Service, Enquiry

# Create your views here.


def CreateUser(request):

    if request.method == "POST":

        fname = request.POST['fname']
        email = request.POST['email']
        passwd = request.POST['passwd']
        mobno = request.POST['mobno']

        if UserInfo.objects.filter(email=email).exists():
            messages.error(
                request,
                "An account with this email already exists. Please login instead."
            )
            return redirect('register')

        UserInfo.objects.create(
            fullname=fname,
            email=email,
            password=make_password(passwd),
            mobile_no=mobno
        )

        messages.success(request, "Registration successful. Please login to continue.")
        return redirect('login')

    return redirect('register')


def GetCreateUserPage(request):

    if 'email' in request.session:
        return redirect('home')

    return render(request, "createuser.html")


def GetLoginPage(request):

    if 'email' in request.session:
        return redirect('home')

    return render(request, "login.html")


def LoginUser(request):

    if request.method == "POST":

        email = request.POST['email']
        passwd = request.POST['passwd']

        user = UserInfo.objects.filter(email=email).first()

        if user and check_password(passwd, user.password):

            request.session['email'] = email
            return redirect('home')

        return render(request, "login.html", {'msg': 'Invalid Email or Password'})

    return render(request, "login.html")


def LogoutUser(request):

    if 'email' in request.session:
        del request.session['email']
        messages.success(request, "You have been logged out successfully.")

    return redirect('login')


def HomePage(request):

    context = {
        'tour_packages': TourPackage.objects.filter(is_active=True),
        'fleet_vehicles': Vehicle.objects.filter(is_active=True)[:6],
    }

    return render(request, "home.html", context)


def AboutPage(request):
    return render(request, "about.html")


def ServicesPage(request):
    services = Service.objects.filter(is_active=True)
    return render(request, 'services.html', {'services': services})




def ContactPage(request):

    if request.method == "POST":

        name = request.POST.get('name')
        mobno = request.POST.get('mobile_no')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')

        Enquiry.objects.create(
            name=name,
            mobile_no=mobno,
            email=email,
            subject=subject,
            message=message
        )

        messages.success(request, "Thank you! Your enquiry has been received. Our team will contact you shortly.")
        return redirect('contact')

    return render(request, 'contact.html')


def VehiclesPage(request):
    vehicles = Vehicle.objects.filter(is_active=True)
    return render(request, 'vehicles.html', {'vehicles': vehicles})


def MyProfilePage(request):

    if 'email' not in request.session:
        messages.info(request, "Please login to view your profile.")
        return redirect('login')

    return render(request, 'profile.html')


def MyBookingsPage(request):

    if 'email' not in request.session:
        messages.info(request, "Please login to view your bookings.")
        return redirect('login')

    return render(request, 'mybookings.html')
