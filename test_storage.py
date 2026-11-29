import parking
import json
import os
import tempfile


def test_backup():
    old_file = parking.FILE

    with tempfile.TemporaryDirectory() as folder:
        parking.FILE = os.path.join(folder, "records.json")

        try:
            first = [{"plate": "DL01AB1234"}]
            second = [{"plate": "WB02AB5678"}]

            parking.save_records(first)
            parking.save_records(second)

            assert parking.load_records() == second

            with open(parking.FILE + ".bak", "r") as f:
                backup = json.load(f)

            assert backup == first

            print("Data saving test: PASS")
            print("Backup creation test: PASS")
            print("Backup data verification: PASS")

        finally:
            parking.FILE = old_file


if __name__ == "__main__":
    test_backup()
