from django.urls import path
from .views import ValidateIDView

urlpatterns = [
    path("validate-id/", ValidateIDView.as_view(), name="validate-id"),
]
