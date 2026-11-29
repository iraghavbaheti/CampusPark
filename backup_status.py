import os
import json
import parking


def check_file(filename):
    if not os.path.exists(filename):
        print(filename, "- Not available")
        return

    try:
        with open(filename, "r", encoding="utf-8") as file:
            records = json.load(file)

        if isinstance(records, list):
            print(filename, "- Valid")
            print("Total records:", len(records))
        else:
            print("Invalid data format")

    except (OSError, ValueError):
        print("Unable to read file or invalid JSON")


print("===== CAMPUSPARK BACKUP STATUS =====")

check_file(parking.FILE)
check_file(parking.FILE + ".bak")
