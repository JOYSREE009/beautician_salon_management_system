from django.contrib import admin
from salon.models import (
    User,
    Beautician,
    Customer,
    Schedule,
    Appointment,
    Service,
    Payment,
    Product
)

# ----- Payment -----
@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'appointment',
        'amount',
        'payment_method',
        'payment_status',
        'payment_date',
    )
    list_filter = ('payment_method', 'payment_status')
    search_fields = ('appointment__customer__email',)

# ----- Appointment -----
@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'customer',
        'service',
        'date',
        'time',
        'status',
    )
    list_filter = ('status', 'service')
    search_fields = ('customer__email',)

# ----- Other models (simple registration) -----
admin.site.register(User)
admin.site.register(Beautician)
admin.site.register(Customer)
admin.site.register(Schedule)
admin.site.register(Service)
admin.site.register(Product)