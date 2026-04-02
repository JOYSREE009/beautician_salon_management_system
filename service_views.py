from django.shortcuts import render, redirect, get_object_or_404
from salon.models.service import Service
from salon.forms.service_forms import ServiceForm


# ---------------- CUSTOMER PAGE ----------------
def service_list(request):
    services = Service.objects.all()
    return render(request, "service/service_list.html", {
        "services": services
    })


# ---------------- ADMIN LIST ----------------
def admin_service_list(request):
    services = Service.objects.all()
    return render(request, 'admin/admin_service_list.html', {
        'services': services
    })


# ---------------- CREATE ----------------
def create_service(request):
    if request.method == 'POST':
        form = ServiceForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('admin_service_list')
    else:
        form = ServiceForm()

    return render(request, 'admin/create_service.html', {'form': form})


# ---------------- UPDATE ----------------
def update_service(request, pk):
    service = get_object_or_404(Service, pk=pk)

    if request.method == 'POST':
        form = ServiceForm(request.POST, instance=service)
        if form.is_valid():
            form.save()
            return redirect('admin_service_list')
    else:
        form = ServiceForm(instance=service)

    return render(request, 'admin/update_service.html', {'form': form})


# ---------------- DELETE ----------------
def delete_service(request, pk):
    service = get_object_or_404(Service, pk=pk)

    if request.method == 'POST':
        service.delete()
        return redirect('admin_service_list')

    return render(request, 'admin/delete_service.html', {'service': service})
