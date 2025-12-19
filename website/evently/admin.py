from django.contrib import admin
from .models import Venue, Schedule, Speaker, Ticket, EventType, GalleryItem, GalleryCategory,Hotel, Contact, TicketOrder

# Register your models here.

@admin.register(Venue)
class VenueAdmin(admin.ModelAdmin):
    list_display = ("name", "capacity", "wifi", "parking", "accessible")
    search_fields = ('title', 'address',)
    list_filter = ('wifi', 'parking', 'accessible',)


@admin.register(Hotel)
class HotelAdmin(admin.ModelAdmin):
    list_display= ('name', 'venue', 'price', 'distance_from_venue')
    search_fields = ('name', 'venue_name')
    list_filter = ('venue',)

@admin.register(Speaker)
class SpeakerAdmin(admin.ModelAdmin):
    list_display = ('name', 'position', 'company_name', 'years_experience')
    search_fields = ('name', 'expertise', 'company_name',)
    list_filter = ('expertise',)

@admin.register(Schedule)
class ScheduleAdmin(admin.ModelAdmin):
    list_display = ('name', 'date', 'start_time', 'event_time', 'is_keynote',)
    search_fields = ('date', 'event_type', 'is_keynote',)
    list_display = ('title', 'speaker',)


@admin.register(GalleryItem)
class GalleryItemAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'priority', 'created_at' )
    search_fields = ('category',)
    list_display = ('title', 'description',)


@admin.register(GalleryCategory)
class GalleryCategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ('name',)


@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('name',) }
    list_display = ('name', 'price', 'quantity', 'sold', 'is_active',)
    list_filter = ('is_active',)
    search_fields = ('name',)


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'created_at',)
    list_filter =('created_at',)
    search_fields = ('name', 'email', 'subject',)


@admin.register(TicketOrder)
class TicketOrderAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'email', 'ticket_type', 'quantity', 'created_at')
    search_fields = ('first_name', 'last_name', 'email', 'ticket_type')
    list_filter = ('ticket_type', 'created_at')
    ordering = ('-created_at',)



