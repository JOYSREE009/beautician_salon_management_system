from django.shortcuts import render, redirect, get_object_or_404
from salon.models.beautician import Beautician
from salon.forms.beautician_forms import BeauticianForm

def beautician_dashboard(request):

    if not request.session.get("user_id"):
        return redirect("login")

    beautician = Beautician.objects.get(user_id=request.session.get("user_id"))

    if request.method == "POST":
        beautician.is_active = not beautician.is_active
        beautician.save()

    return render(request, "beautician/dashboard.html", {
        "beautician": beautician
    })

def create_beautician(request):
    if request.method == 'POST':
        form = BeauticianForm(request.POST)
        if form.is_valid():
            beautician = form.save(commit=False)
            beautician.save()
            return redirect('beautician_list')
    else:
        form = BeauticianForm()
    return render(request, 'beautician/create_beautician.html', {'form': form})

def update_beautician(request, pk):
    beautician = get_object_or_404(Beautician, pk=pk)
    if request.method == 'POST':
        form = BeauticianForm(request.POST, instance=beautician)
        if form.is_valid():
            form.save()
            return redirect('beautician_list')
    else:
        form = BeauticianForm(instance=beautician)
    return render(request, 'beautician/update_beautician.html', {'form': form})

def delete_beautician(request, pk):
    beautician = get_object_or_404(Beautician, pk=pk)
    if request.method == 'POST':
        beautician.delete()
        return redirect('beautician_list')
    return render(request, 'beautician/delete_beautician.html', {'beautician': beautician})

def beautician_list(request):
    status = request.GET.get('status')

    if status == 'working':
        beauticians = Beautician.objects.filter(is_active=True)
    elif status == 'not_working':
        beauticians = Beautician.objects.filter(is_active=False)
    else:
        beauticians = Beautician.objects.all()

    total = Beautician.objects.count()
    working = Beautician.objects.filter(is_active=True).count()
    not_working = Beautician.objects.filter(is_active=False).count()

    context = {
        'beauticians': beauticians,
        'total': total,
        'working': working,
        'not_working': not_working
    }

    return render(request, 'beautician/beautician_list.html', context)