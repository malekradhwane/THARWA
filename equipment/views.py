from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Equipment
from .forms import EquipmentForm

def equipment_detail(request, pk):
    equipment = get_object_or_404(Equipment, pk=pk)
    return render(request, 'equipment/detail.html', {'equipment': equipment})

@login_required(login_url='/accounts/login/')
def add_equipment(request):
    if request.method == 'POST':
        form = EquipmentForm(request.POST)
        if form.is_valid():
            equipment = form.save(commit=False)
            equipment.owner = request.user # ربط المعدة بالمالك الحالي
            equipment.save()
            return redirect('main_app:home')
    else:
        form = EquipmentForm()
    return render(request, 'equipment/add_equipment.html', {'form': form})
