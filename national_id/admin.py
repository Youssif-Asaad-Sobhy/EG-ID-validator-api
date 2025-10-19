from django.contrib import admin
from .models import APIKey, RequestLog

@admin.register(APIKey)
class APIKeyAdmin(admin.ModelAdmin):
    list_display = ("name", "key", "is_active", "created_at")
    readonly_fields = ("created_at",)

@admin.register(RequestLog)
class RequestLogAdmin(admin.ModelAdmin):
    list_display = ("input_id", "api_key", "created_at", "success")
    readonly_fields = ("created_at",)
