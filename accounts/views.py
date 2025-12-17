from django.contrib.auth import login
from django.shortcuts import render, redirect
from django.views.decorators.http import require_http_methods
from .models import User
from .services import request_otp, verify_otp

@require_http_methods(["GET", "POST"])
def login_phone(request):
    if request.method == "POST":
        phone = (request.POST.get("phone") or "").strip()
        if not phone:
            return render(request, "accounts/login_phone.html", {"error": "شماره را وارد کن"})

        try:
            request_otp(phone)
        except ValueError:
            return render(request, "accounts/login_phone.html", {"error": "لطفاً کمی صبر کن و دوباره تلاش کن"})

        request.session["pending_phone"] = phone
        return redirect("accounts:verify_otp")

    return render(request, "accounts/login_phone.html")

@require_http_methods(["GET", "POST"])
def verify_otp_view(request):
    phone = request.session.get("pending_phone")
    if not phone:
        return redirect("accounts:login_phone")

    if request.method == "POST":
        code = (request.POST.get("code") or "").strip()
        if verify_otp(phone, code):
            user, _ = User.objects.get_or_create(phone_number=phone, defaults={"first_name": ""})
            login(request, user)
            request.session.pop("pending_phone", None)
            return redirect("home")
        return render(request, "accounts/verify_otp.html", {"error": "کد اشتباه است یا منقضی شده"})

    return render(request, "accounts/verify_otp.html")
