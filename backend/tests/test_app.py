import os
import sys
import tempfile
import unittest

# Configure isolated SQLite database before importing backend.app
_TEMP_DIR = tempfile.TemporaryDirectory()
os.environ["DB_PATH"] = os.path.join(_TEMP_DIR.name, "test_events.db")
os.environ["SECRET_KEY"] = "test-secret-key"

BACKEND_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

import app as backend_app  # noqa: E402


class BackendApiSmokeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        backend_app.app.testing = True
        cls.client = backend_app.app.test_client()

    @classmethod
    def tearDownClass(cls):
        _TEMP_DIR.cleanup()

    def test_health_endpoint(self):
        res = self.client.get("/health")
        self.assertEqual(res.status_code, 200)
        data = res.get_json()
        self.assertEqual(data["status"], "healthy")
        self.assertEqual(data["database"], "connected")

    def test_root_endpoint_when_backend_only(self):
        if backend_app.app.static_folder is None:
            res = self.client.get("/")
            self.assertEqual(res.status_code, 200)
            data = res.get_json()
            self.assertEqual(data["status"], "running")

    def test_events_and_stats_endpoints(self):
        res = self.client.get("/api/events")
        self.assertEqual(res.status_code, 200)
        self.assertIsInstance(res.get_json(), list)

        stats_res = self.client.get("/api/stats")
        self.assertEqual(stats_res.status_code, 200)
        self.assertIn("total_events", stats_res.get_json())

    def test_ml_endpoints(self):
        trending = self.client.get("/api/ml/trending")
        self.assertEqual(trending.status_code, 200)
        self.assertIn("trending", trending.get_json())

        search = self.client.get("/api/ml/search?q=hackathon")
        self.assertEqual(search.status_code, 200)
        self.assertIn("results", search.get_json())

    def test_auth_register_and_login_flow(self):
        email = "ci.student@kiit.ac.in"
        password = "password123"
        reg_res = self.client.post(
            "/api/auth/register",
            json={"email": email, "password": password, "name": "CI Student"},
        )
        self.assertEqual(reg_res.status_code, 201)
        token = reg_res.get_json()["token"]
        self.assertTrue(token)

        login_res = self.client.post(
            "/api/auth/login",
            json={"email": email, "password": password},
        )
        self.assertEqual(login_res.status_code, 200)
        self.assertIn("token", login_res.get_json())

        me_res = self.client.get(
            "/api/auth/me",
            headers={"Authorization": f"Bearer {token}"},
        )
        self.assertEqual(me_res.status_code, 200)
        self.assertEqual(me_res.get_json()["email"], email)

    def test_cors_allows_vercel_origin(self):
        origin = "https://event-navigator.vercel.app"
        res = self.client.get("/api/events", headers={"Origin": origin})
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.headers.get("Access-Control-Allow-Origin"), origin)


if __name__ == "__main__":
    unittest.main()
