from django.test import TestCase, Client
import json

class MeEndpointTests(TestCase):
    def setUp(self):
        self.client = Client()

    def test_me_endpoint_structure(self):
        resp = self.client.get("/me")
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(resp["Content-Type"].split(";")[0], "application/json")

        data = resp.json()
        # top-level keys
        self.assertIn("status", data)
        self.assertIn("user", data)
        self.assertIn("timestamp", data)
        self.assertIn("fact", data)

        self.assertEqual(data["status"], "success")
        # user fields
        self.assertIn("email", data["user"])
        self.assertIn("name", data["user"])
        self.assertIn("stack", data["user"])

        # timestamp appears to be ISO-ish and ends with Z
        self.assertTrue(isinstance(data["timestamp"], str))
        self.assertTrue(data["timestamp"].endswith("Z"))
