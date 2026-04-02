from django.shortcuts import render, redirect, get_object_or_404
from salon.models.product import Product            
from salon.forms.product_forms import ProductForm   



def create_product(request):
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('product_list')
    else:
        form = ProductForm()
    return render(request, 'admin/product/create_product.html', {'form': form})



def product_list(request):
    products = Product.objects.all()
    return render(request, 'admin/product/product_list.html', {'products': products})



def update_product(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        form = ProductForm(request.POST, instance=product)
        if form.is_valid():
            form.save()
            return redirect('product_list')
    else:
        form = ProductForm(instance=product)
    return render(request, 'admin/product/update_product.html', {'form': form})



def delete_product(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        product.delete()
        return redirect('product_list')
    return render(request, 'admin/product/product_list.html', {'product': product})
