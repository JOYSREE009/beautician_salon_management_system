from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from salon.models import Appointment


# ===============================
# ADMIN DASHBOARD
# ===============================
def admin_dashboard(request):
    if not request.session.get("user_id"):
        return redirect("login")

    if request.session.get("user_role") != "admin":
        messages.error(request, "Access denied.")
        return redirect("home")

    return render(request, "admin/admin_dashboard.html")
