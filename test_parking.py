import unittest
import tempfile
import os
import parking


class TestParking(unittest.TestCase):

    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.old_file = parking.FILE
        parking.FILE = os.path.join(
            self.folder.name, "records.json"
        )

        self.car = {
            "plate": "DL01AB1234",
            "category": "Faculty",
            "person_id": "DEMO001",
            "name": "Demo Faculty",
            "phone": "9000000000",
            "destination": "Academic Block",
            "department": "CSE",
            "members": "1"
        }

    def test_entry(self):
        result = parking.enter_vehicle(self.car)
        self.assertIn("A01", result)

    def test_duplicate(self):
        parking.enter_vehicle(self.car)
        result = parking.enter_vehicle(self.car)
        self.assertIn("already inside", result)

    def test_invalid_members(self):
        self.car["members"] = "abc"
        result = parking.enter_vehicle(self.car)
        self.assertIn("valid number", result)

    def tearDown(self):
        parking.FILE = self.old_file
        self.folder.cleanup()


if __name__ == "__main__":
    unittest.main()
