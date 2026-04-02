from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import get_user_model
from salon.models.service import Service
from salon.models.appointment import Appointment
from salon.models.customer import Customer
from salon.models.payment import Payment

User = get_user_model()


# ===============================
# CREATE APPOINTMENT (CUSTOMER)
# ===============================
def create_appointment(request):

    service_id = request.GET.get("service_id")

    user_id = request.session.get("user_id")
    if not user_id:
        return redirect("login")

    user = User.objects.get(id=user_id)

    selected_service = None

    if service_id:
        selected_service = Service.objects.get(id=service_id)

    if request.method == "POST":
        service_id = request.POST.get("service_id")
        date = request.POST.get("date")
        time = request.POST.get("time")

        service = Service.objects.get(id=service_id)

        customer, created = Customer.objects.get_or_create(
            user=user,
            defaults={
                "Name": user.name,
                "Phone": user.phone or "0000000000",
                "Address": "Not provided",
                "Gender": "Not specified",
                "Age": 18
            }
        )

        appointment = Appointment.objects.create(
            customer=customer,
            service=service.ServiceName,
            date=date,
            time=time,
            status="Pending"
        )

        # ✅ AUTO CREATE PAYMENT (DYNAMIC PRICE)
        Payment.objects.create(
            appointment=appointment,
            amount=service.Price,   # 🔥 FIXED HERE
            payment_method="cash",
            payment_status="pending"
        )

        messages.success(request, f"Appointment booked! Price: ₹{service.Price}")
        return redirect("customer_appointment_list")

    return render(request, "appointment/create_appointment.html", {
        "selected_service": selected_service
    })


# ===============================
# CUSTOMER APPOINTMENT LIST
# ===============================
def customer_appointment_list(request):

    user_id = request.session.get("user_id")
    if not user_id:
        return redirect("login")

    try:
        customer = Customer.objects.get(user_id=user_id)
        appointments = Appointment.objects.filter(customer=customer).order_by("-created_at")
    except Customer.DoesNotExist:
        appointments = []

    return render(request, "appointment/customer_appointment_list.html", {
        "appointments": appointments
    })


# ===============================
# ADMIN APPOINTMENT LIST (FIXED 🔥)
# ===============================
def admin_appointment_list(request):

    if not request.session.get("user_id"):
        return redirect("login")

    appointments = Appointment.objects.select_related("customer").all().order_by("-created_at")

    return render(request, "admin/admin_appointment_list.html", {
        "appointments": appointments
    })


# ===============================
# UPDATE STATUS (CONFIRM / CANCEL)
# ===============================
def update_appointment_status(request, appointment_id, action):

    appointment = get_object_or_404(Appointment, id=appointment_id)

    if action == "confirm":
        appointment.status = "Confirmed"
        messages.success(request, "Appointment confirmed.")

    elif action == "cancel":
        appointment.status = "Cancelled"
        messages.warning(request, "Appointment cancelled.")

    appointment.save()

    return redirect("admin_appointment_list")


# ===============================
# UPDATE APPOINTMENT (ADMIN)
# ===============================
def update_appointment(request, pk):

    appointment = get_object_or_404(Appointment, pk=pk)

    if request.method == "POST":
        appointment.service = request.POST.get("service")
        appointment.date = request.POST.get("date")
        appointment.time = request.POST.get("time")
        appointment.save()

        return redirect("admin_appointment_list")

    return render(request, "appointment/update_appointment.html", {
        "appointment": appointment
    })
# ===============================
# DELETE APPOINTMENT (ADMIN)
# ===============================
def delete_appointment(request, pk):

    appointment = get_object_or_404(Appointment, pk=pk)

    appointment.delete()

    messages.success(request, "Appointment deleted.")
    return redirect("admin_appointment_list")