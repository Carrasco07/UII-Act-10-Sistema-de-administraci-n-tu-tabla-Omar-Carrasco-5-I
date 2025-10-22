# app_producto/views.py

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .forms import ProductoForm
from .models import Producto

def lista_productos(request):
    productos = Producto.objects.all()
    return render(request, 'app_producto/lista_productos.html', {'productos': productos})

def add_producto(request):
    if request.method == 'POST':
        form = ProductoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, '¡Artículo mágico agregado exitosamente!')
            return redirect('lista_productos')
    else:
        form = ProductoForm()
    return render(request, 'app_producto/add_producto.html', {'form': form})

def edit_producto(request, pk):
    producto = get_object_or_404(Producto, pk=pk)
    if request.method == 'POST':
        form = ProductoForm(request.POST, instance=producto)
        if form.is_valid():
            form.save()
            messages.success(request, f'¡"{producto.nombre}" actualizado con éxito!')
            return redirect('lista_productos')
    else:
        form = ProductoForm(instance=producto)
    return render(request, 'app_producto/edit_producto.html', {'form': form, 'producto': producto})

def delete_producto(request, pk):
    producto = get_object_or_404(Producto, pk=pk)
    if request.method == 'POST':
        producto.delete()
        messages.info(request, f'El artículo "{producto.nombre}" ha sido eliminado del inventario.')
    return redirect('lista_productos')