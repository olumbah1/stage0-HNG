from django.shortcuts import render

# Create your views here.
import os
import logging
from datetime import datetime
import requests

from django.http import JsonResponse
from django.views.decorators.http import require_GET

logger = logging.getLogger(__name__)

CAT_FACT_URL = "https://catfact.ninja/fact"  # fetches {"fact": "...", "length": 123}

@require_GET
def me(request):
    """
    GET /me
    Returns:
    {
      "status": "success",
      "user": { "email": "...", "name": "...", "stack": "Python/Django" },
      "timestamp": "<UTC ISO8601 with Z>",
      "fact": "<random cat fact or fallback>"
    }
    """
    email = os.getenv("USER_EMAIL", "youremail@example.com")
    name = os.getenv("USER_NAME", "Your Full Name")
    stack = os.getenv("USER_STACK", "Python/Django")

    # Default fallback
    fact = "A cat fact couldn't be fetched at this time."

    # Fetch external cat fact with timeout and error handling
    try:
        resp = requests.get(CAT_FACT_URL, timeout=3)  # 3s timeout
        resp.raise_for_status()
        data = resp.json()
        fact_candidate = data.get("fact")
        if fact_candidate:
            fact = fact_candidate
    except requests.RequestException:
        logger.exception("Failed to fetch cat fact from %s", CAT_FACT_URL)
        # keep fallback fact

    # Current UTC time in ISO 8601 format with Z (milliseconds)
    timestamp = datetime.utcnow().isoformat(timespec="milliseconds") + "Z"

    payload = {
        "status": "success",
        "user": {
            "email": email,
            "name": name,
            "stack": stack
        },
        "timestamp": timestamp,
        "fact": fact
    }

    response = JsonResponse(payload, json_dumps_params={"ensure_ascii": False})
    # Add simple CORS header so your endpoint is usable from browsers (adjust as needed)
    response["Access-Control-Allow-Origin"] = "*"
    return response
