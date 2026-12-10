from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Booking
from equipment.models import Equipment
from datetime import datetime

@login_required(login_url='/accounts/login/')
def request_booking(request, equipment_id):
    equipment = get_object_or_404(Equipment, id=equipment_id)
    if request.method == 'POST':
        start_str = request.POST.get('start_date')
        end_str = request.POST.get('end_date')
        if start_str and end_str:
            start_date = datetime.strptime(start_str, '%Y-%m-%d').date()
            end_date = datetime.strptime(end_str, '%Y-%m-%d').date()
            
            if start_date >= end_date:
                messages.error(request, "تاريخ النهاية يجب أن يكون بعد تاريخ البداية.")
            else:
                days = (end_date - start_date).days
                total_price = days * equipment.price_per_day
                
                Booking.objects.create(
                    equipment=equipment,
                    client=request.user,
                    start_date=start_date,
                    end_date=end_date,
                    total_price=total_price
                )
                messages.success(request, "تم إرسال طلب الحجز بنجاح إلى المالك!")
                return redirect('bookings:client_bookings')
    return redirect('equipment:detail', pk=equipment_id)

@login_required(login_url='/accounts/login/')
def owner_requests(request):
    requests = Booking.objects.filter(equipment__owner=request.user).order_by('-created_at')
    return render(request, 'bookings/owner_requests.html', {'requests': requests})

@login_required(login_url='/accounts/login/')
def client_bookings(request):
    bookings = Booking.objects.filter(client=request.user).order_by('-created_at')
    return render(request, 'bookings/client_bookings.html', {'bookings': bookings})

@login_required(login_url='/accounts/login/')
def approve_booking(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id, equipment__owner=request.user)
    booking.status = 'confirmed'
    booking.save()
    messages.success(request, "تمت الموافقة على الطلب.")
    return redirect('bookings:owner_requests')

@login_required(login_url='/accounts/login/')
def reject_booking(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id, equipment__owner=request.user)
    booking.status = 'rejected'
    booking.save()
    messages.warning(request, "تم رفض الطلب.")
    return redirect('bookings:owner_requests')
