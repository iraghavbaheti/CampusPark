BENNETT CAMPUS PARKING - BASIC PYTHON PROJECT

This is a simplified educational prototype, not an official university system.
Use fictional names, numbers and IDs for demonstration.

WINDOWS CMD (recommended for submission/demo)
1. Extract the full ZIP folder.
2. Install Python 3.9 or newer if needed (Add Python to PATH).
3. Double-click START_CMD.bat, or open CMD in this folder and type:
   python main.py

LOCALHOST (optional)
1. Close the CMD program before running the web version.
2. Double-click START_LOCALHOST.bat, or type: python web.py
3. Open http://localhost:8000 in Chrome or Edge.
4. Press Ctrl+C in the server terminal to stop it.
On Mac/Linux use python3 main.py or python3 web.py in Terminal.
No pip installation or internet connection is required after Python is installed.

WHAT IT DOES
1. Vehicle entry: selects Student, Faculty or Staff, collects relevant details,
   checks permission for Student and Staff, and assigns a free bay.
2. Vehicle exit: records exit time, calculates duration and frees the bay.
3. View parking: shows free bays and active vehicles.
4. Vehicle history: searches previous visits using the registration number.

EXAMPLE STUDENT ENTRY (fictional)
Plate: WB02AB2026; enrollment: DEMO001; driver: Demo Driver;
relation: Parent; contact: 9000000000; people: 2; destination: Hostel;
permission reference: DEMO-SLIP-1; permission verified: yes.
Exit the car, then enter it again to see how history is preserved.

FILES
main.py - simple input, print, while loop and numbered menu
parking.py - shared functions, dictionaries, lists, JSON, datetime
web.py - optional basic local HTTP server and plain HTML form
records.json - generated automatically on first successful entry

VIVA IN SIMPLE WORDS
A list stores all visits. Each visit is a dictionary. JSON saves that list so it
survives a restart. The allocation function loops through slots and chooses the
first free bay in the vehicle's category. If a plate has an entry without an exit,
it cannot enter twice. When exiting, datetime calculates the parking duration.
The same plate can visit again after exiting; its earlier record is kept.
The web version calls the same functions as the CMD version.

LIMITATIONS / DESIGN CHOICES
- 39 illustrative bays: 15 faculty (A), 20 student (B), 4 logistics (D).
- This simpler version removes reservations (including faculty), QR, OCR,
  networking, logins, dashboards, automatic notifications and separate approvals.
- Student and staff approval is a manual guard check with a reference; no actual
  email verification or campus identity registry. Faculty IDs are manually entered.
- Both versions share one JSON file; run only one version at a time to avoid
  simultaneous writes. It is intentionally not a production or multi-user system.
- Web version runs on this computer only. Keep personal data out of the demo.

Final usability update: CMD repeats the passenger count prompt for invalid input, without losing previously entered fields.
