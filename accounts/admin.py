from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    model = User
    fieldsets = UserAdmin.fieldsets + (
        ("Phone", {"fields": ("phone_number",)}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Phone", {"fields": ("phone_number",)}),
    )
    list_display = ("phone_number", "is_staff", "is_active")
    search_fields = ("phone_number",)
