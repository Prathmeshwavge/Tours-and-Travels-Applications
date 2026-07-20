from django.db import models

# Create your models here.
class UserInfo(models.Model):
    fullname = models.CharField(max_length=250)
    email = models.EmailField(primary_key = True)
    password = models.CharField(max_length = 250)
    mobile_no = models.BigIntegerField()
    created_at = models.DateField(auto_now_add = True, null = True)

    class Meta:
        db_table = "userinfo"



# Tour Packages
class TourPackage(models.Model):

    name = models.CharField(max_length=150)
    location = models.CharField(max_length=150, help_text="e.g. Satara District, Maharashtra")
    description = models.TextField(help_text="Short 1-2 line description shown on the card")
    image = models.ImageField(upload_to='tour_packages/')
    duration = models.CharField(max_length=100, help_text="e.g. '2 Days / 1 Night'")
    starting_price = models.DecimalField(max_digits=10, decimal_places=2)
    is_active = models.BooleanField(default=True)
    display_order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "tour_package"
        ordering = ['display_order', 'name']

    def __str__(self):
        return self.name



class Vehicle(models.Model):

    FUEL_CHOICES = [
        ('Petrol', 'Petrol'),
        ('Diesel', 'Diesel'),
        ('CNG', 'CNG'),
        ('Electric', 'Electric'),
    ]

    TRANSMISSION_CHOICES = [
        ('Manual', 'Manual'),
        ('Automatic', 'Automatic'),
    ]

    vehicle_name = models.CharField(max_length=150, help_text="e.g. Swift Dzire, Innova Crysta")
    vehicle_type = models.CharField(max_length=100, help_text="e.g. Sedan, SUV, Tempo Traveller, Mini Bus, Luxury Bus")
    image = models.ImageField(upload_to='vehicles/')
    seat_capacity = models.PositiveIntegerField()
    is_ac = models.BooleanField(default=True)
    fuel_type = models.CharField(max_length=20, choices=FUEL_CHOICES, default='Diesel')
    transmission = models.CharField(max_length=20, choices=TRANSMISSION_CHOICES, default='Manual')
    price_per_km = models.DecimalField(max_digits=8, decimal_places=2, null=True, blank=True)
    is_available = models.BooleanField(default=True)
    is_active = models.BooleanField(default=True)
    display_order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "vehicle"
        ordering = ['display_order', 'vehicle_name']

    def __str__(self):
        return f"{self.vehicle_name} ({self.vehicle_number})"



# Services

class Service(models.Model):

    title = models.CharField(max_length=150)
    description = models.TextField()
    icon_class = models.CharField(
        max_length=100,
        default='bi-check-circle',
        help_text="Bootstrap Icon class, e.g. bi-car-front, bi-airplane, bi-people"
    )
    is_active = models.BooleanField(default=True)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        db_table = "service"
        ordering = ['display_order', 'title']

    def __str__(self):
        return self.title



# Enquiry

class Enquiry(models.Model):

    name = models.CharField(max_length=150)
    mobile_no = models.CharField(max_length=15)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "enquiry"
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} - {self.subject}"