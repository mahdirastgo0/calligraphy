from django.urls import path
from . import views

app_name = "accounts"

urlpatterns = [
    path("login/phone/", views.login_phone, name="login_phone"),
    path("login/verify/", views.verify_otp_view, name="verify_otp"),
]
