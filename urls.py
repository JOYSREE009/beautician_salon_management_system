from django.urls import path

from salon.views import (
    user_views,
    customer_views,
    beautician_views,
    appointment_views,
    payment_views,
    service_views,
    product_views,
    schedule_views,
    admin_views,
    contact_views  # ✅ ADD THIS
)

urlpatterns = [

    # ================= AUTH =================
    path("", user_views.login_user, name="login"),
    path("login/", user_views.login_user, name="login"),
    path("signup/", user_views.signup_user, name="signup"),
    path("verify-otp/", user_views.verify_otp, name="verify_otp"),
    path("resend-otp-signup/", user_views.resend_otp_signup, name="resend_otp_signup"),
    path("logout/", user_views.logout_user, name="logout"),

    # ================= PASSWORD RESET =================
    path("forgot-password/", user_views.forgot_password, name="forgot_password"),
    path("reset-otp/", user_views.reset_otp, name="reset_otp"),
    path("resend-otp-reset/", user_views.resend_otp_reset, name="resend_otp_reset"),
    path("reset-password/", user_views.reset_password, name="reset_password"),

    # ================= HOME =================
    path("home/", user_views.home, name="home"),

    # ================= USERS =================
    path("users/", user_views.user_list, name="user_list"),
    path("users/create/", user_views.create_user, name="create_user"),
    path("users/update/<int:pk>/", user_views.update_user, name="update_user"),
    path("users/delete/<int:pk>/", user_views.delete_user, name="delete_user"),

    # ================= CUSTOMERS =================
    path("customers/", customer_views.customer_list, name="customer_list"),
    path("customers/create/", customer_views.create_customer, name="create_customer"),
    path("customers/update/<int:pk>/", customer_views.update_customer, name="update_customer"),
    path("customers/delete/<int:pk>/", customer_views.delete_customer, name="delete_customer"),
    path("customers/manage/", customer_views.manage_customers, name="manage_customers"),

    # ================= BEAUTICIANS =================
    path("beauticians/", beautician_views.beautician_list, name="beautician_list"),
    path("beauticians/create/", beautician_views.create_beautician, name="create_beautician"),
    path("beauticians/update/<int:pk>/", beautician_views.update_beautician, name="update_beautician"),
    path("beauticians/delete/<int:pk>/", beautician_views.delete_beautician, name="delete_beautician"),

    # ================= SERVICES (CUSTOMER) =================
    path("services/", service_views.service_list, name="service_list"),

    # ================= SERVICES (ADMIN) =================
    path("dashboard/services/", service_views.admin_service_list, name="admin_service_list"),
    path("dashboard/services/create/", service_views.create_service, name="create_service"),
    path("dashboard/services/update/<int:pk>/", service_views.update_service, name="update_service"),
    path("dashboard/services/delete/<int:pk>/", service_views.delete_service, name="delete_service"),

    # ================= PRODUCTS =================
    path("products/", product_views.product_list, name="product_list"),
    path("products/create/", product_views.create_product, name="create_product"),
    path("products/update/<int:pk>/", product_views.update_product, name="update_product"),
    path("products/delete/<int:pk>/", product_views.delete_product, name="delete_product"),

    # ================= SCHEDULES =================
    path("schedules/", schedule_views.schedule_list, name="schedule_list"),
    path("schedules/create/", schedule_views.create_schedule, name="create_schedule"),
    path("schedules/update/<int:pk>/", schedule_views.update_schedule, name="update_schedule"),
    path("schedules/delete/<int:pk>/", schedule_views.delete_schedule, name="delete_schedule"),

    # ================= APPOINTMENTS (CUSTOMER) =================
    path("appointments/", appointment_views.customer_appointment_list, name="customer_appointment_list"),
    path("appointments/create/", appointment_views.create_appointment, name="create_appointment"),

    # ================= APPOINTMENTS (ADMIN) =================
    path("dashboard/appointments/", appointment_views.admin_appointment_list, name="admin_appointment_list"),
    path("dashboard/appointments/<int:appointment_id>/<str:action>/", appointment_views.update_appointment_status, name="update_appointment_status"),
    path("dashboard/appointments/update/<int:pk>/", appointment_views.update_appointment, name="update_appointment"),
    path("dashboard/appointments/delete/<int:pk>/", appointment_views.delete_appointment, name="delete_appointment"),

    # ================= PAYMENTS =================
    path("payments/", payment_views.payment_list, name="payment_list"),
    path("payments/create/<int:appointment_id>/", payment_views.create_payment, name="create_payment"),
    path("payments/update/<int:pk>/", payment_views.update_payment, name="update_payment"),
    path("payments/delete/<int:pk>/", payment_views.delete_payment, name="delete_payment"),

    # ================= ADMIN DASHBOARD =================
    path("dashboard/", admin_views.admin_dashboard, name="admin_dashboard"),
    path("panel/dashboard/", admin_views.admin_dashboard, name="panel_dashboard"),
    
     path('contact/', contact_views.contact_view, name='contact'),
]
