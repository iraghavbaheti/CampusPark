# Common Python functions used by CMD and localhost.
import json
import os
from datetime import datetime

FILE = os.path.join(os.path.dirname(__file__), 'records.json')
ZONES = {'Student': ('B', 20), 'Faculty': ('A', 15), 'Staff': ('D', 4)}
TEAMS = ['Stores', 'Mess', 'Cleaning', 'Managing team', 'Office']


def load_records():
    if not os.path.exists(FILE):
        return []
    with open(FILE, 'r', encoding='utf-8') as f:
        return json.load(f)


def save_records(records):
    with open(FILE, 'w', encoding='utf-8') as f:
        json.dump(records, f, indent=4)


def clean_plate(plate):
    plate = plate.upper()
    plate = ''.join(plate.split())
    plate = plate.replace('-', '')
    return plate


def get_history(plate):
    plate = clean_plate(plate)
    records = load_records()
    return [r for r in records if r['plate'] == plate]
def available_slots(records, category):
    zone, count = ZONES[category]
    used = {r['slot'] for r in records if not r['exit']}
    return [zone + str(i).zfill(2) for i in range(1, count + 1)
            if zone + str(i).zfill(2) not in used]
def enter_vehicle(details):
    plate = clean_plate(details.get('plate', ''))
    category = details.get('category', '')

    if not plate or not plate.isalnum() or category not in ZONES:
        return 'Invalid vehicle number or category.'

    if not any(c.isalpha() for c in plate):
        return 'Vehicle number must contain letters.'

    if not any(c.isdigit() for c in plate):
        return 'Vehicle number must contain digits.'
    required = ['person_id', 'name', 'phone', 'destination']
    if category == 'Student':
        required += ['relation', 'permission']
    elif category == 'Faculty':
        required += ['department']
    else:
        required += ['team', 'goods', 'permission']
        if details.get('team') not in TEAMS:
            return 'Select a valid staff team.'
    for field in required:
        if not details.get(field, '').strip():
            return 'Missing field: ' + field
    if len(details['phone']) != 10 or not details['phone'].isdigit():
        return 'Enter a 10-digit contact number.'
    try:
        members = int(details.get('members', ''))
        if members < 1:
            return 'Number of members must be at least 1.'
    except ValueError:
        return 'Enter a valid number of members.'
    if category != 'Faculty' and details.get('verified', '').lower() != 'yes':
        return 'Entry denied: permission must be checked by the guard.'
    records = load_records()
    for r in records:
        if r['plate'] == plate and not r['exit']:
            return 'Vehicle is already inside campus.'
    slots = available_slots(records, category)
    if not slots:
        return 'Parking full for this category.'
    record = details.copy()
    record.update({'plate': plate, 'members': members, 'slot': slots[0],
                   'entry': datetime.now().isoformat(timespec='seconds'),
                   'exit': '', 'duration': ''})
    records.append(record)
    save_records(records)
    return 'Entry recorded. Parking slot: ' + slots[0]


def exit_vehicle(plate):
    records = load_records()
    for r in records:
        if r['plate'] == clean_plate(plate) and not r['exit']:
                       now = datetime.now()
            entry_time = datetime.fromisoformat(r['entry'])

            if now < entry_time:
                return 'Invalid parking duration. Check system time.'
            minutes = int((now - datetime.fromisoformat(r['entry'])).total_seconds() / 60)
            r['exit'] = now.isoformat(timespec='seconds')
            r['duration'] = str(minutes // 60) + ' hr ' + str(minutes % 60) + ' min'
            save_records(records)
            return 'Exit recorded. Stay: ' + r['duration'] + '. Slot freed: ' + r['slot']
    return 'No active entry found for this vehicle.'
