from django.shortcuts import render, redirect, get_object_or_404
from salon.models.payment import Payment             
from salon.forms.payment_forms import PaymentForm     
from salon.models.appointment import Appointment
from django.contrib import messages

#---------------Create_Payment---------------#

def create_payment(request, appointment_id):
    appointment = get_object_or_404(Appointment, id=appointment_id)
    
    # 🚫 Block payment if appointment is cancelled
    if appointment.status == "Cancelled":
        messages.error(request, "Cannot make payment for cancelled appointment.")
        return redirect("customer_appointment_list")

    # 🔥 Check if payment already exists
    existing_payment = Payment.objects.filter(appointment=appointment).first()

    if request.method == 'POST':
        if existing_payment:
            # ✅ UPDATE existing payment
            form = PaymentForm(request.POST, instance=existing_payment)
        else:
            # ✅ CREATE new payment
            form = PaymentForm(request.POST)

        if form.is_valid():
            payment = form.save(commit=False)
            payment.appointment = appointment
            payment.save()

            messages.success(request, "Payment processed successfully.")
            return redirect('customer_appointment_list')
    else:
        if existing_payment:
            form = PaymentForm(instance=existing_payment)
        else:
            form = PaymentForm()

    return render(request, 'payment/create_payment.html', {
        'form': form,
        'appointment': appointment
    })
    
#-----------Payment_List-------------#    
    
def payment_list(request):
    payments = Payment.objects.all()
    return render(request, 'payment/payment_list.html', {'payments': payments})

#------------Update_Payment-------------#

def update_payment(request, pk):
    payment = get_object_or_404(Payment, pk=pk)
    if request.method == 'POST':
        form = PaymentForm(request.POST, instance=payment)
        if form.is_valid():
            form.save()
            return redirect('payment_list')
    else:
        form = PaymentForm(instance=payment)
    return render(request, 'payment/update_payment.html', {'form': form})

#-------------Delete_Payment-----------#

def delete_payment(request, pk):
    payment = get_object_or_404(Payment, pk=pk)
    if request.method == 'POST':
        payment.delete()
        return redirect('payment_list')
    return render(request, 'payment/delete_payment.html', {'payment': payment})
