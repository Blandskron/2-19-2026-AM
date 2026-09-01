from django.shortcuts import render, get_object_or_404, redirect
from productos.models import Producto
from productos.forms import ProductoForm


# =========================
# CRUD PRODUCTOS - FRONTEND
# =========================

# SELECT - READ
def product_list(request):
    products = Producto.objects.all()
    return render(request, 'productos_front/product_list.html', {'products': products})


# CREATE
def product_create(request):
    if request.method == 'POST':
        form = ProductoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('productos_front:product_list')
    else:
        form = ProductoForm()
    return render(request, 'productos_front/product_form.html', {'form': form})


# UPDATE
def product_update(request, pk):
    product = get_object_or_404(Producto, pk=pk)
    if request.method == 'POST':
        form = ProductoForm(request.POST, instance=product)
        if form.is_valid():
            form.save()
            return redirect('productos_front:product_list')
    else:
        form = ProductoForm(instance=product)
    return render(request, 'productos_front/product_form.html', {'form': form})


# DELETE
def product_delete(request, pk):
    product = get_object_or_404(Producto, pk=pk)
    if request.method == 'POST':
        product.delete()
        return redirect('productos_front:product_list')
    return render(request, 'productos_front/product_confirm_delete.html', {'product': product})
