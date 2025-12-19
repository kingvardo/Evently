from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from . models import Speaker, EventType, Schedule, Venue, GalleryCategory, GalleryItem, Ticket, TicketOrder, Contact 

# Create your views here.
def index(request):
    return render(request, 'Evently/index.html')

def about(request):
    return render(request, 'Evently/about.html')

def schedule(request):
    events = Schedule.objects.all().order_by('date', 'start_time')
    day1 = Schedule.objects.filter(day=1)
    day2 = Schedule.objects.filter(day=2)
    day3 = Schedule.objects.filter(day=3)
    return render(request, 'Evently/schedule.html', {
        'events':events,
        'day1': day1,
        'day2':day2,
        'day3':day3
        })

def speakers(request):
    speakers = Speaker.objects.all()
    return render(request, 'Evently/speakers.html', {"speakers": speakers})

def speaker_details(request,pk):
    speaker = get_object_or_404(Speaker, pk=pk)
    schedules = speaker.schedules.all().order_by("date", "start_time")
    return render(request, 'Evently/speaker-details.html', {
        "speaker":speaker,
        "schedules":schedules
        })

def venue(request):
    venue = Venue.objects.filter(is_featured=True).first()
    return render(request, 'Evently/venue.html', {"venue":venue})

def venue_details(request, pk):
    venues = get_object_or_404(Venue, pk=pk)
    return render(request, 'Evently/venue.html', {"venues":venues})

def buy_tickets(request):
    tickets = Ticket.objects.filter(is_active=True).order_by("price")
    if request.method == "POST":
        ticket_type = request.POST.get("ticket_type"),
        first_name = request.POST.get("first_name")
        last_name = request.POST.get("last_name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        company = request.POST.get("company")
        job_title = request.POST.get("job_title")
        quantity = request.POST.get("quantity")
        dietary = request.POST.get("dietary")
        special_requests = request.POST.get("special_requests")
        terms_accepted = True if request.POST.get("terms") else False
        newsletter = True if request.POST.get("newsletter") else False

        if not terms:
            messages.error(request, "You must agree to the terms.")
            return redirect("buy_ticket")
        
        TicketOrder.objects.create(
            ticket_type = ticket_type,
            first_name = first_name,
            last_name = last_name,
            email = email,
            phone = phone,
            company =company,
            job_title = job_title,
            quantity = quantity,
            dietary = dietary,
            special_requests = special_requests,
            newsletter = newsletter,
        )

        messages.success(request, "Your ticket order was submitted successfully!")
        # return redirect("ticket_success")
    return render(request, "Evently/buy-tickets.html", {"tickets":tickets})


def contact(request):
    if request.method == 'POST':
        name = request.POST.get("name")
        email = request.POST.get("email")
        subject = request.POST.get("subject")
        message = request.POST.get("message")

        Contact.objects.create(
            name = name,
            email = email,
            subject = subject,
            message = message
        )
        messages.success(request, "Your message has been sent successfully!")
        return redirect("contact")

    return render(request, 'Evently/contact.html')



def ticket(request):
    tickets = Ticket.objects.all()
    return render(request, 'Evently/tickets.html', {"tickets":tickets})

def ticket_details(request,pk):
    tickets = get_object_or_404(Ticket, pk=pk)
    return render(request, 'Evently/tickets.html', {"tickets":tickets})

def terms(request):
    return render(request, 'Evently/terms.html')

def gallery(request):
    gallerys = GalleryItem.objects.all()
    return render(request, 'Evently/gallery.html', {"gallerys":gallerys})

def privacy(request):
    return render(request, 'Evently/privacy.html')

def E_404(request):
    return render(request, 'Evently/404.html')
