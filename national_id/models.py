from django.db import models
from django.utils import timezone

class APIKey(models.Model):
    name = models.CharField(max_length=100)
    key = models.CharField(max_length=128, unique=True) 
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.name} ({'active' if self.is_active else 'inactive'})"

class RequestLog(models.Model):
    api_key = models.ForeignKey(APIKey, null=True, blank=True, on_delete=models.SET_NULL)
    created_at = models.DateTimeField(default=timezone.now)
    ip = models.CharField(max_length=45, null=True, blank=True)
    input_id = models.CharField(max_length=20)
    success = models.BooleanField(default=False)
    response_summary = models.JSONField(null=True, blank=True)

    def __str__(self):
        return f"{self.input_id} @ {self.created_at.isoformat()}"
