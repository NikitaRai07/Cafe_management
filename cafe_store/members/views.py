from django.shortcuts import render,redirect
from .models import MenuItem

def dashboard(request):
    if request.method =='POST':
        name = request.POST.get('name')
        price = request.POST.get('price')
        food_type = request.POST.get('food_type')

        MenuItem.objects.create(
            name=name,
            price=price,
            is_veg=(food_type == 'veg')
       )

        return redirect('dashboard')

    items = MenuItem.objects.all()
    return render(request,'members/dashboard.html',{'items':items})
    
