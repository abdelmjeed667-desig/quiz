from django.shortcuts import render, redirect, get_object_or_404
from .models import Product
from django.forms import ModelForm
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse, HttpResponseNotAllowed
import json

class ProductForm(ModelForm):
    class Meta:
        model = Product
        fields = '__all__'


def index(request):
    products = Product.objects.all()
    return render(request, 'shop/index.html', {'products': products})


@login_required
def add_customer(request):
    form = ProductForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('index')

    return render(request, 'shop/form.html', {'form': form})


@login_required
def update_customer(request, id):
    product = get_object_or_404(Product, id=id)
    form = ProductForm(request.POST or None, instance=product)

    if form.is_valid():
        form.save()
        return redirect('index')

    return render(request, 'shop/form.html', {'form': form})


@login_required
def delete_customer(request, id):
    product = get_object_or_404(Product, id=id)

    if request.method == 'POST':
        product.delete()
        return redirect('index')

    return render(request, 'shop/delete.html')


def products_api(request):
    if request.method == 'GET':
        products = list(Product.objects.values())
        return JsonResponse({'products': products})

    if request.method == 'POST':
        try:
            data = json.loads(request.body.decode('utf-8'))
        except json.JSONDecodeError:
            return JsonResponse({'error': 'Invalid JSON'}, status=400)

        form = ProductForm(data)
        if form.is_valid():
            product = form.save()
            return JsonResponse({'product': {
                'id': product.id,
                'name': product.name,
                'description': product.description,
                'price': str(product.price),
                'stock': product.stock,
            }}, status=201)

        return JsonResponse({'errors': form.errors}, status=400)

    return HttpResponseNotAllowed(['GET', 'POST'])