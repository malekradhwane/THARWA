from django.urls import path
from . import views

app_name = 'bookings'

urlpatterns = [
    path('request/<int:equipment_id>/', views.request_booking, name='request'),
    path('my-requests/', views.owner_requests, name='owner_requests'),
    path('my-bookings/', views.client_bookings, name='client_bookings'),
    path('approve/<int:booking_id>/', views.approve_booking, name='approve'),
    path('reject/<int:booking_id>/', views.reject_booking, name='reject'),
]
