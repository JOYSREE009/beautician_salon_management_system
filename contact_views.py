from django.shortcuts import render, redirect
from django.contrib import messages

def contact_view(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        message = request.POST.get("message")

        if not name or not email or not message:
            messages.error(request, "All fields are required!")
            return redirect("contact")

        # Debug (remove later if you want)
        print("Name:", name)
        print("Email:", email)
        print("Message:", message)

        messages.success(request, "Message sent successfully! 💖")
        return redirect("contact")

    return render(request, "contact.html")