from django.test import TestCase, Client
from .validators import validate_and_extract, luhn_checksum
from django.urls import reverse
from .models import APIKey

class ValidatorTests(TestCase):
    def test_luhn_checksum_and_validate(self):
        base13 = "2950101150123"[:13]  # example 13-digit base
        checksum = luhn_checksum(base13)
        full = base13 + str(checksum)
        res = validate_and_extract(full)
        self.assertTrue(res["valid_format"])
        self.assertIsNotNone(res["checksum_valid"])
        self.assertIn("birthdate", res)

class APITest(TestCase):
    def setUp(self):
        self.client = Client()
        self.api_key = APIKey.objects.create(name="testkey", key="testkey123", is_active=True)

    def test_bad_format_returns_400(self):
        url = reverse("validate-id")
        resp = self.client.post(url, {"national_id": "abc"}, content_type="application/json", HTTP_X_API_KEY="testkey123")
        self.assertEqual(resp.status_code, 400)

    def test_success_path(self):
        base13 = "2950101150123"[:13]
        checksum = luhn_checksum(base13)
        full = base13 + str(checksum)
        url = reverse("validate-id")
        resp = self.client.post(url, {"national_id": full}, content_type="application/json", HTTP_X_API_KEY="testkey123")
        self.assertEqual(resp.status_code, 200)
        body = resp.json()
        self.assertTrue(body.get("valid_format"))
