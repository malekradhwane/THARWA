from django.shortcuts import render
from equipment.models import Equipment

def home(request):
    equipments = Equipment.objects.filter(is_available=True).order_by('-created_at')
    
    # البحث بالكلمة المفتاحية
    query = request.GET.get('q')
    if query:
        equipments = equipments.filter(name__icontains=query) | equipments.filter(location__icontains=query)
    
    # التصفية حسب القسم
    category = request.GET.get('category')
    if category in ['AGRI', 'BTP']:
        equipments = equipments.filter(category=category)
        
    # التصفية حسب الولاية
    wilaya = request.GET.get('wilaya')
    if wilaya in ['Annaba', 'Guelma', 'El Tarf']:
        equipments = equipments.filter(wilaya=wilaya)

    context = {
        'equipments': equipments,
        'query': query,
        'selected_category': category,
        'selected_wilaya': wilaya,
    }
    return render(request, 'main_app/home.html', context)
