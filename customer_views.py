from django.shortcuts import render, redirect, get_object_or_404
from salon.forms.customer_forms import CustomerForm
from salon.models.customer import Customer
from salon.models.user import User
from salon.models.appointment import Appointment
from salon.models.payment import Payment


def manage_customers(request):
    if not request.session.get("user_id"):
        return redirect("login")

    customers = Customer.objects.select_related('user').all()

    # Attach appointment & payment manually
    customer_data = []

    for customer in customers:
        appointment = Appointment.objects.filter(customer=customer).first()
        payment = Payment.objects.filter(customer=customer).first()

        customer_data.append({
            "customer": customer,
            "appointment": appointment,
            "payment": payment
        })

    return render(request, 'customer/manage_customers.html', {
        "customer_data": customer_data
    })

def customer_home(request):
    user_id = request.session.get("user_id")

    if not user_id:
        return redirect("login")

    user = User.objects.get(id=user_id)

    customer, created = Customer.objects.get_or_create(
        user=user,
        defaults={
            "Name": user.name,
            "Phone": user.phone if user.phone else "",
            "Address": "",
            "Gender": "",
            "Age": 0
        }
    )

    return render(request, "home.html", {"customer": customer})


def create_customer(request):
    if not request.session.get("user_id"):
        return redirect("login")

    if request.method == 'POST':
        form = CustomerForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['Email']
            name = form.cleaned_data['Name']

            user = User.objects.create(
                name=name,
                email=email,
                role='customer',
                phone=form.cleaned_data['Phone']
            )

            customer = form.save(commit=False)
            customer.user = user
            customer.save()

            return redirect('customer_list')
    else:
        form = CustomerForm()

    return render(request, 'customer/create_customer.html', {'form': form})


def update_customer(request, pk):
    if not request.session.get("user_id"):
        return redirect("login")

    customer = get_object_or_404(Customer, pk=pk)

    form = CustomerForm(
        request.POST or None,
        instance=customer,
        initial={'Email': customer.user.email}
    )

    if request.method == 'POST' and form.is_valid():
        customer.user.email = form.cleaned_data['Email']
        customer.user.name = form.cleaned_data['Name']
        customer.user.phone = form.cleaned_data['Phone']
        customer.user.save()

        form.save()
        return redirect('customer_list')

    return render(request, 'customer/update_customer.html', {'form': form})


def delete_customer(request, pk):
    if not request.session.get("user_id"):
        return redirect("login")

    customer = get_object_or_404(Customer, pk=pk)

    if request.method == 'POST':
        customer.user.delete()
        customer.delete()
        return redirect('customer_list')

    return render(request, 'customer/delete_customer.html', {'customer': customer})


def customer_list(request):
    if not request.session.get("user_id"):
        return redirect("login")

    customers = Customer.objects.all()

    return render(request, 'customer/customer_list.html', {'customers': customers})