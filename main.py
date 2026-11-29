# Run this file for the basic CMD project.
from parking import *


def new_entry():
    d = {}
    d['plate'] = input('Vehicle number: ').strip()
    old = get_history(d['plate'])
    if old:
        print('Last visit:', old[-1]['category'], old[-1]['person_id'],
              old[-1]['destination'])
    print('1. Student\n2. Faculty\n3. Staff / Logistics')
    choice = input('Select category: ')
    if choice not in ['1', '2', '3']:
        print('Invalid choice')
        return
    d['category'] = ['Student', 'Faculty', 'Staff'][int(choice) - 1]
    if choice == '1':
        d['person_id'] = input('Student enrollment number: ')
        d['name'] = input('Driver name: ')
        d['relation'] = input('Relation with student: ')
    elif choice == '2':
        d['person_id'] = input('Faculty Bennett ID: ')
        d['department'] = input('Department: ')
        d['name'] = input('Faculty name: ')
    else:
        print('Teams:', ', '.join(TEAMS))
        d['team'] = input('Receiving team (as listed): ')
        d['person_id'] = input('Receiving staff ID: ')
        d['name'] = input('Driver name: ')
        d['goods'] = input('Loading / unloading / service details: ')
    d['phone'] = input('Contact number: ').strip()
    while True:
        d['members'] = input('Total people including driver: ')
        if d['members'].isdigit() and int(d['members']) > 0:
            break
        print('Enter a positive whole number. Try again.')
    d['destination'] = input('Destination block: ')
    if choice != '2':
        d['permission'] = input('Permission email or slip reference: ')
        d['verified'] = input('Permission checked by guard? (yes/no): ').strip()
    print(enter_vehicle(d))


def show_parking():
    records = load_records()
    print('\nParking availability')
    for category in ZONES:
        print(category, ':', len(available_slots(records, category)),
              '/', ZONES[category][1], 'free')
    print('\nVehicles inside:')
    for r in records:
        if not r['exit']:
            print(r['plate'], '|', r['category'], '|', r['slot'], '|', r['entry'])


def show_history():
    records = get_history(input('Vehicle number: '))
    if not records:
        print('No previous visits.')
    for r in records:
        print('\n--- Visit ---')
        for key, value in r.items():
            print(key, ':', value or '-')


def main():
    while True:
        print('\n===== BENNETT CAMPUS PARKING =====')
        print('1. Vehicle entry\n2. Vehicle exit\n3. View parking\n4. Vehicle history\n5. Close program')
        choice = input('Enter choice: ')
        if choice == '1':
            new_entry()
        elif choice == '2':
            print(exit_vehicle(input('Vehicle number: ')))
        elif choice == '3':
            show_parking()
        elif choice == '4':
            show_history()
        elif choice == '5':
            break
        else:
            print('Invalid choice. Try again.')


if __name__ == '__main__':
    main()
