from django.db import models
from django.urls import reverse
from django.contrib.auth import get_user_model

User = get_user_model
# Create your models here.

#Venue
class Venue(models.Model):
    name = models.CharField(max_length=255)
    title = models.CharField(max_length=255)
    address = models.TextField(blank=True)
    image = models.ImageField(upload_to='venue/', null=True, blank=True)
    capacity = models.PositiveBigIntegerField(null=True, blank=True)
    wifi = models.BooleanField(default=False)
    parking = models.BooleanField(default=False)
    accessible = models.BooleanField(default=False)
    descriptions = models.TextField(blank=True)
    map_embed = models.URLField(max_length=500, blank=True, help_text="Html for map iframe or link") 
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return self.name
    

class Hotel(models.Model):
    venue = models.ForeignKey(Venue, on_delete=models.CASCADE, related_name="hotels")
    name = models.CharField(max_length=225)
    price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    website = models.URLField(max_length=500, blank=True, null=True)
    image = models.ImageField(upload_to='hotels/', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    distance_from_venue = models.CharField(max_length=225, blank=True, null=True, help_text="e.g., '0.5 miles'")

#Speaker   
class Speaker(models.Model):
    name = models.CharField(max_length=255)
    position = models.CharField(max_length=255)
    company_name = models.CharField(max_length=255, blank=True, null=True)
    bio = models.TextField(blank=True)
    photo = models.ImageField(upload_to='speakers/', null=True, blank=True)
    website = models.URLField(max_length=500, blank=True, null=True)
    twitter = models.URLField(max_length=500, blank=True, null=True)
    linkedin = models.URLField(max_length=500, blank=True, null=True)
    title = models.CharField(max_length=255)
    expertise = models.CharField(max_length=255)
    professions = models.CharField(max_length=255)
    comments = models.TextField(help_text= "this will be displayed in italic as a highlighted comment",blank=True)
    years_experience = models.PositiveIntegerField(default=0)
    number_sessions = models.PositiveIntegerField(default=0)
    companies_advised = models.PositiveIntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)

    def expertise_list(self):
        return [e.strip() for e in self.expertise.split(",") if e.strip()]

    def __str__(self):
        return self.name

#Event
class EventType(models.TextChoices):
    KEYNOTE = "keynote", "Keynote"
    TALK = "talk", "Talk"
    NETWORKING = "networking", "Networking"
    OTHER = "other", "Other"
    PANEL = "Panel Discussion", "Panel Discusssion"

#Schedule

class TrackTypes(models.TextChoices):
    DEVELOPMENT = "development", "Development"
    DESIGN = "design", "Design"
    BUSINESS = "business", "Business Track"


class Schedule(models.Model):
    title = models.CharField( max_length=500)
    speaker =models.ForeignKey("Speaker", on_delete=models.SET_NULL, null=True, related_name = "schedules")

    venue   =models.ForeignKey("Venue", on_delete=models.SET_NULL, null=True)

    is_keynote = models.BooleanField(default=False)
    date = models.DateField()
    start_time = models.TimeField()

    duration_minutes = models.PositiveBigIntegerField(default=30)
    event_type = models.CharField(max_length=250, choices=EventType.choices, default=EventType.TALK)
    track = models.CharField(max_length=20, choices=TrackTypes, null=True, blank=True)
    day = models.PositiveBigIntegerField(help_text="1 = Day 1, 2 = Day 2, 3 = Day 3", default=1)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["date", "start_time"]

    def __str__(self):
        return f"{self.title} - {self.date} {self.start_time}"
    
    def end_time(self):
        from datetime import datetime, timedelta
        dt = datetime.combine(self.date, self.start_time)
        return(dt + timedelta(minutes= self.duration_minutes)).time()
    
# Gallery
class GalleryCategory(models.Model):
    name = models.CharField(max_length=255)
    slug = models.SlugField(unique=True)

    def __str__(self):
        return self.name
    

class GalleryItem(models.Model):
    category = models.ForeignKey(GalleryCategory, on_delete= models.SET_NULL, null=True, related_name="items")


    title = models.CharField(max_length=255)
    image = models.ImageField(upload_to='gallery/')
    description = models.TextField(blank=True, null=True)

    priority = models.PositiveBigIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)


    class Meta:
        ordering = ['priority', 'created_at']

        def __str__(self):
            return self.title

# Contact       
class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.subject}"
    

# Tickets 
class Ticket(models.Model):
    name = models.CharField(max_length=255)
    slug = models.SlugField(unique=True)

    price = models.DecimalField(max_digits=10, decimal_places=0)
    description = models.TextField(blank=True, null=True)

    quantity = models.PositiveBigIntegerField(default=0)
    sold = models.PositiveBigIntegerField(default=0)

    sales_start = models.DateField(blank=True, null=True)
    sales_end = models.DateTimeField(blank=True, null=True)

    benefits = models.TextField(blank=True, null=True,help_text = "List benefits separated by line break")
    availability = models.TextField(blank=True, null=True)

    is_active =models.BooleanField(default=True)
    most_popular =models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering =["price"]

    def benefits_list(self):
        return [e.strip() for e in self.benefits.split(",") if e.strip()]

    def __str__(self):
            return self.name
        
        # check if tickets is still on sale

    def is_on_sale(self):
        from django.utils import timezone
        now = timezone.now()

        if not self.is_actice:
            return False
            
        if self.sales_start and now < self.sales_start:
            return False
            
        if self.sales_end and now > self.sales_end:
            return False
            
        if self.quantity <= self.sold:
            return False
            
        return True
       
class TicketOrder(models.Model):
    ticket_type = models.CharField(max_length=50)
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    company = models.CharField(max_length=120, blank=True)
    job_title = models.CharField(max_length=120, blank=True)
    quantity = models.IntegerField(default=1)
    dietary = models.TextField(blank=True)
    special_requests = models.TextField(blank=True)
    terms_accepted = models.BooleanField(default=False) 
    newsletter = models.BooleanField(default=False) 
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name} - {self.ticket_type}"


# class Contact(models.Model):
#     name = models.CharField(max_length= 225)
#     email = models.EmailField(max_length=225)
#     subject = models.CharField(max_length=225)
#     message = models.CharField()
#     created_at = models.DateTimeField(auto_now_add=True)

#     def __str__(self):
#         return self.name

