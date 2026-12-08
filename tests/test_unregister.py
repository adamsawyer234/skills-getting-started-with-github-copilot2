import unittest

from fastapi.testclient import TestClient

from src.app import activities, app


class UnregisterActivityTests(unittest.TestCase):
    def setUp(self):
        self.activity_name = "Unregister Test Activity"
        self.email = "student@example.edu"
        activities[self.activity_name] = {
            "description": "Test activity",
            "schedule": "Test schedule",
            "max_participants": 5,
            "participants": [self.email, "another@example.edu"],
        }
        self.client = TestClient(app)

    def tearDown(self):
        activities.pop(self.activity_name, None)

    def test_unregister_removes_only_the_selected_participant(self):
        response = self.client.delete(
            f"/activities/{self.activity_name}/signup",
            params={"email": self.email},
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            activities[self.activity_name]["participants"],
            ["another@example.edu"],
        )

    def test_unregister_returns_not_found_for_unregistered_student(self):
        response = self.client.delete(
            f"/activities/{self.activity_name}/signup",
            params={"email": "not-signed-up@example.edu"},
        )

        self.assertEqual(response.status_code, 404)
        self.assertEqual(
            activities[self.activity_name]["participants"],
            [self.email, "another@example.edu"],
        )


if __name__ == "__main__":
    unittest.main()
