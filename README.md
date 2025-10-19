# Egyptian National ID Validator API (Django + DRF)

## Overview
This project exposes a single endpoint:
POST /api/validate-id/
Body JSON: { "national_id": "29001011234567" }
Returns parsed fields and validation results (format, birthdate, governorate, gender, checksum_valid, etc).

Features:
- Format & date validation
- API-Key auth via X-API-KEY header
- Rate limiting per API key (DRF throttling)
- Request logging for usage tracking (RequestLog model)

## Run locally
1. Create a virtualenv
   python -m venv .venv
   source .venv/bin/activate
2. Install
   pip install -r requirements.txt
3. Run migrations
   python manage.py migrate
4. Create an API key (via Django admin or shell)
   python manage.py shell
   > from national_id.models import APIKey
   > APIKey.objects.create(name="local", key="local-test-key", is_active=True)
5. Run server
   python manage.py runserver

## Example request
curl -X POST http://127.0.0.1:8000/api/validate-id/ \
  -H "Content-Type: application/json" \
  -H "X-API-KEY: local-test-key" \
  -d '{"national_id":"29501011501234"}'

## Notes and Decisions
- Rate limiting uses DRF throttling.
- API keys are stored in plain text in this demo; in production store hashed keys and expose key creation endpoint with limited permissions.
- RequestLog stores a JSON summary of responses for billing; can be aggregated to compute usage.

## Tests
Run:
  python manage.py test
