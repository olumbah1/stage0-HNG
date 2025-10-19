# Stage 0 — Dynamic Profile Endpoint (Django)

## Overview
This project implements a GET `/me` endpoint that returns profile information and a random cat fact fetched dynamically from the Cat Facts API.

Response format:
```json
{
  "status": "success",
  "user": {
    "email": "<your email>",
    "name": "<your full name>",
    "stack": "<your backend stack>"
  },
  "timestamp": "<current UTC time in ISO 8601 format>",
  "fact": "<random cat fact>"
}
