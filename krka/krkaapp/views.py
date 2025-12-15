from itertools import product

from django.shortcuts import render, redirect, get_object_or_404
from .models import Product, Warehouse, History
from django.utils import timezone, dateformat


def home_view(request):
    products = Product.objects.all()
    return render(request, 'home.html', {'products': products})

def create_view(request):
    places = Warehouse.objects.all()
    if request.method == 'POST':
        Product.objects.create(
            name = request.POST.get('name',''),
            quantity = request.POST.get('quantity', 0),
            price = request.POST.get('price', 0),
            place_id = request.POST.get('place')

        )
        return redirect('home')
    return render(request, 'form.html', {'places': places})


def update_view(request,id):
    product = get_object_or_404(Product,id=id)
    places = Warehouse.objects.all()
    if request.method == 'POST':
        place_id_previous = get_object_or_404(Warehouse,id=product.place_id)
        product.place_id = request.POST.get('place')
        product.save()
        History.objects.create(
            from_warehouse=place_id_previous,
            to_warehouse=get_object_or_404(Warehouse,id=product.place_id),
            product=get_object_or_404(Product,id=id),
            date_of_move=dateformat.format(timezone.localtime(timezone.now()),'Y-m-d',)
        )
        return redirect('home')
    return render(request, 'update.html', {
        'product': product,
        'places': places,
        'place_id': product.place_id
                                         })

def delete_view(request,id):
    Product.objects.get(id=id).delete()
    return redirect('home')

def history_view(request):
    histories = History.objects.all().select_related('from_warehouse','to_warehouse', 'product')
    return render(request, 'history.html', {'histories': histories})
