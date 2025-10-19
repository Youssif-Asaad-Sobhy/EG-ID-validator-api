from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.utils import timezone
from .serializers import NationalIDInputSerializer
from .validators import validate_and_extract
from .models import APIKey, RequestLog

def get_api_key_from_request(request):
    key = request.META.get("HTTP_X_API_KEY")
    if not key:
        return None
    try:
        return APIKey.objects.get(key=key, is_active=True)
    except APIKey.DoesNotExist:
        return None

class ValidateIDView(APIView):
    authentication_classes = []
    permission_classes = []

    def post(self, request):
        serializer = NationalIDInputSerializer(data=request.data)
        api_key_obj = get_api_key_from_request(request)

        if not serializer.is_valid():
            RequestLog.objects.create(
                api_key=api_key_obj,
                ip=request.META.get("REMOTE_ADDR"),
                input_id=request.data.get("national_id", ""),
                created_at=timezone.now(),
                success=False,
                response_summary={"errors": serializer.errors},
            )
            return Response({"errors": serializer.errors}, status=status.HTTP_400_BAD_REQUEST)

        national_id = serializer.validated_data["national_id"]
        result = validate_and_extract(national_id)

        RequestLog.objects.create(
            api_key=api_key_obj,
            ip=request.META.get("REMOTE_ADDR"),
            input_id=national_id,
            created_at=timezone.now(),
            success=(len(result.get("errors", [])) == 0 and result.get("checksum_valid", True)),
            response_summary={
                "birthdate": result.get("birthdate"),
                "checksum_valid": result.get("checksum_valid"),
                "governorate": result.get("governorate_name"),
            }
        )

        # If API key is present but invalid, we choose to return 403 for clarity
        if request.META.get("HTTP_X_API_KEY") and not api_key_obj:
            return Response({"detail": "Invalid API Key"}, status=status.HTTP_403_FORBIDDEN)

        return Response(result, status=status.HTTP_200_OK)
