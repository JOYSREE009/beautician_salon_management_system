import random
import string
from datetime import timedelta
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.hashers import make_password, check_password
from django.core.mail import send_mail
from django.utils import timezone
from django.conf import settings

from salon.models.user import User
from salon.forms.user_forms import UserForm
from salon.models.appointment import Appointment

# ------------------ User CRUD ------------------#

def create_user(request):
    if request.method == 'POST':
        form = UserForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.password = make_password(form.cleaned_data["password"])
            user.save()
            return redirect('user_list')
    else:
        form = UserForm()
    return render(request, 'user/create_user.html', {'form': form})


def user_list(request):
    users = User.objects.all()
    return render(request, 'user/user_list.html', {'users': users})


def update_user(request, pk):
    user = get_object_or_404(User, pk=pk)
    if request.method == 'POST':
        form = UserForm(request.POST, instance=user)
        if form.is_valid():
            form.save()
            return redirect('user_list')
    else:
        form = UserForm(instance=user)
    return render(request, 'user/update_user.html', {'form': form})


def delete_user(request, pk):
    user = get_object_or_404(User, pk=pk)
    if request.method == 'POST':
        user.delete()
        return redirect('user_list')
    return render(request, 'user/delete_user.html', {'user': user})


# ------------------ CAPTCHA ------------------#

def generate_captcha():
    return ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))

# ------------------ Signup ------------------#


def signup_user(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        role = request.POST.get("role")
        password = request.POST.get("password")

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already exists")
            return redirect("signup")

        otp_code = str(random.randint(100000, 999999))

        user = User.objects.create(
            name=name,
            email=email,
            phone=phone,
            role=role,
            password=make_password(password),
            otp=otp_code,
            otp_created_at=timezone.now(),
            is_verified=False,
        )

        send_mail(
            "Your OTP Verification Code",
            f"Your OTP is: {otp_code}",
            settings.EMAIL_HOST_USER,
            [email],
        )

        request.session["verify_email"] = email
        messages.success(request, "OTP sent to your email")
        return redirect("verify_otp")

    return render(request, "registration.html")


#-------------------------verify otp----------------------------------#

def verify_otp(request):
    email = request.session.get("verify_email")
    if not email:
        messages.error(request, "Session expired. Please signup again.")
        return redirect("signup")

    if request.method == "POST":
        entered_otp = request.POST.get("otp")
        try:
            user = User.objects.get(email=email)

            if user.otp != entered_otp:
                messages.error(request, "Invalid OTP")
                return redirect("verify_otp")

            # Check expiry (2 minutes)
            if timezone.now() > user.otp_created_at + timedelta(minutes=2):
                messages.error(request, "OTP expired! Please resend OTP.")
                return redirect("resend_otp_signup")

            # OTP valid
            user.is_verified = True
            user.otp = None
            user.otp_created_at = None
            user.save()
            messages.success(request, "OTP verified. You can now login.")
            return redirect("login")

        except User.DoesNotExist:
            messages.error(request, "User not found")
            return redirect("signup")

    return render(request, "verify_otp.html")


def resend_otp_signup(request):
    email = request.session.get("verify_email")
    if not email:
        messages.error(request, "Session expired. Please signup again.")
        return redirect("signup")

    try:
        user = User.objects.get(email=email)
        otp_code = str(random.randint(100000, 999999))
        user.otp = otp_code
        user.otp_created_at = timezone.now()
        user.save()

        send_mail(
            subject="Your OTP Verification Code",
            message=f"Your OTP is: {otp_code}",
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=[email],
            fail_silently=False,
        )

        messages.success(request, "OTP resent successfully. Please check your email.")
        return redirect("verify_otp")

    except User.DoesNotExist:
        messages.error(request, "User not found")
        return redirect("signup")

# ------------------ Login ------------------#
def login_user(request):

    if request.method == "GET":
        captcha_code = generate_captcha()
        request.session["captcha_code"] = captcha_code
        return render(request, "login.html", {"captcha_code": captcha_code})

    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")
        user_captcha = request.POST.get("captcha")
        real_captcha = request.session.get("captcha_code")

        # ✅ CAPTCHA CHECK
        if not real_captcha or not user_captcha or user_captcha.upper() != real_captcha:
            messages.error(request, "Invalid CAPTCHA. Please try again.")
            captcha_code = generate_captcha()
            request.session["captcha_code"] = captcha_code
            return render(request, "login.html", {"captcha_code": captcha_code})

        try:
            user = User.objects.get(email=email)

            # ✅ OTP verified check
            if hasattr(user, "is_verified") and not user.is_verified:
                messages.error(request, "Please verify OTP before login.")
                return redirect("login")

            # ✅ PASSWORD CHECK
            if check_password(password, user.password):

                request.session["user_id"] = user.id
                request.session["user_name"] = user.name
                request.session["user_role"] = user.role
                request.session["user_email"] = user.email

                # ✅ ROLE BASED REDIRECT
                if user.role == "admin":
                    return redirect("admin_dashboard")

                elif user.role == "customer":
                    return redirect("home")

                elif user.role == "beautician":
                    return redirect("home")

                else:
                    return redirect("home")

            else:
                messages.error(request, "Invalid password")

        except User.DoesNotExist:
            messages.error(request, "Email does not exist")

        captcha_code = generate_captcha()
        request.session["captcha_code"] = captcha_code
        return render(request, "login.html", {"captcha_code": captcha_code})

#------------------------------------home------------------------#

def home(request):
    # 🔐 Block admin from home
    if request.session.get("user_role") == "admin":
        return redirect("admin_dashboard")

    return render(request, "home.html")

# ------------------ Forgot Password ------------------#

def forgot_password(request):
    if request.method == "POST":
        email = request.POST.get("email")
        try:
            user = User.objects.get(email=email)
            otp_code = str(random.randint(100000, 999999))
            user.otp = otp_code
            user.otp_created_at = timezone.now()
            user.save()

            send_mail(
                subject="Password Reset OTP",
                message=f"Your password reset OTP is: {otp_code}",
                from_email=settings.EMAIL_HOST_USER,
                recipient_list=[email],
                fail_silently=False,
            )

            request.session["reset_email"] = email
            messages.success(request, "OTP sent to your email.")
            return redirect("reset_otp")

        except User.DoesNotExist:
            messages.error(request, "Email not found.")
            return redirect("forgot_password")

    return render(request, "forgot_password.html")

#-----------------------------reset otp------------------------------------#

def reset_otp(request):
    email = request.session.get("reset_email")
    if not email:
        messages.error(request, "Session expired.")
        return redirect("forgot_password")

    if request.method == "POST":
        entered_otp = request.POST.get("otp")
        try:
            user = User.objects.get(email=email)

            if not user.otp or user.otp != entered_otp:
                messages.error(request, "Invalid OTP.")
                return redirect("reset_otp")

            if timezone.now() > user.otp_created_at + timedelta(minutes=2):
                messages.error(request, "OTP expired! Please resend OTP.")
                return redirect("resend_otp_reset")

            # OTP valid
            request.session["otp_verified"] = True
            user.otp = None
            user.otp_created_at = None
            user.save()
            messages.success(request, "OTP verified. You can now set a new password.")
            return redirect("reset_password")

        except User.DoesNotExist:
            messages.error(request, "User not found.")
            return redirect("forgot_password")

    return render(request, "reset/reset_otp.html")

#-----------------------------resend otp reset------------------------------#

def resend_otp_reset(request):
    email = request.session.get("reset_email")
    if not email:
        messages.error(request, "Session expired.")
        return redirect("forgot_password")

    try:
        user = User.objects.get(email=email)
        otp_code = str(random.randint(100000, 999999))
        user.otp = otp_code
        user.otp_created_at = timezone.now()
        user.save()

        send_mail(
            subject="Password Reset OTP",
            message=f"Your password reset OTP is: {otp_code}",
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=[email],
            fail_silently=False,
        )

        messages.success(request, "OTP resent successfully. Please check your email.")
        return redirect("reset_otp")

    except User.DoesNotExist:
        messages.error(request, "User not found.")
        return redirect("forgot_password")

#-------------------------------reset password---------------------------#

def reset_password(request):
    if not request.session.get("otp_verified"):
        messages.error(request, "Please verify OTP first.")
        return redirect("reset_otp")

    if request.method == "POST":
        new_password = request.POST.get('new_password')
        confirm_password = request.POST.get('confirm_password')
        if new_password != confirm_password:
            messages.error(request, "Passwords do not match!")
            return render(request, 'reset_password.html')

        email = request.session.get('reset_email')
        if not email:
            messages.error(request, "Session expired. Try again.")
            return redirect('forgot_password')

        try:
            user = User.objects.get(email=email)
            user.password = make_password(new_password)
            user.save()

            # Clear session
            request.session.pop("otp_verified", None)
            request.session.pop("reset_email", None)

            messages.success(request, "Password reset successfully! Please login.")
            return redirect('login')

        except User.DoesNotExist:
            messages.error(request, "User not found!")
            return redirect('forgot_password')

    return render(request, 'reset/reset_password.html')

# ------------------ Logout ------------------#

def logout_user(request):
    request.session.flush()
    messages.success(request, "You have been logged out.")
    return redirect("login")

# ------------------ Appointments ------------------#

def customer_appointment_list(request):
    if not request.session.get("user_id"):
        return redirect("login")

    if request.session.get("user_role") != "customer":
        messages.error(request, "Access denied.")
        return redirect("home")

    appointments = Appointment.objects.filter(
        email=request.session.get("user_email")
    ).order_by('-created_at')

    return render(
        request,
        "customer_appointment_list.html",
        {"appointments": appointments}
    )

def admin_appointment_list(request):
    if not request.session.get("user_id"):
        return redirect("login")

    if request.session.get("user_role") != "admin":
        messages.error(request, "Access denied.")
        return redirect("home")

    appointments = Appointment.objects.all().order_by('-created_at')

    return render(
        request,
        "admin/admin_appointment_list.html",
        {"appointments": appointments}
    )
