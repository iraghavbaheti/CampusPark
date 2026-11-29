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
    def test_invalid_phone(self):
        self.car["phone"] = "12345"
        result = parking.enter_vehicle(self.car)
        self.assertIn("10-digit", result)

    def test_unknown_vehicle_exit(self):
        result = parking.exit_vehicle("XX1234")
        self.assertIn("No active entry", result)

    def test_plate_format(self):
        result = parking.clean_plate("dl-01 ab1234")
        self.assertEqual(result, "DL01AB1234")
            def test_vehicle_exit(self):
        parking.enter_vehicle(self.car)
        result = parking.exit_vehicle(self.car["plate"])
        self.assertIn("Slot freed: A01", result)

    def test_repeat_visit(self):
        parking.enter_vehicle(self.car)
        parking.exit_vehicle(self.car["plate"])
        parking.enter_vehicle(self.car)

        history = parking.get_history(self.car["plate"])
        self.assertEqual(len(history), 2)
    def tearDown(self):
        parking.FILE = self.old_file
        self.folder.cleanup()


if __name__ == "__main__":
    unittest.main()
