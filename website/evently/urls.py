from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('index/', views.index, name='index'),
    path('about/', views.about, name='about'),
    path('schedule/', views.schedule, name='schedule'),
    path('speakers/', views.speakers, name='speakers'),
    path('venue/', views.venue, name='venue'),
    path('contact/', views.contact, name='contact'),
    path('buy-tickets/', views.buy_tickets, name='buy-tickets'),
    path('tickets/', views.ticket, name='tickets'),
    path('speaker-details/<int:pk>/', views.speaker_details, name='speaker-details'),
    path('gallery/', views.gallery, name='gallery'),
    path('terms/', views.terms, name='terms'),
    path('privacy/', views.privacy, name='privacy'),
    path('404/', views.E_404, name='404'),
]
