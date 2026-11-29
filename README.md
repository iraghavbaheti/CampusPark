# CampusPark — Smart Campus Parking Management

A basic Python project for Computational Thinking and Programming (2026CSAE100), Bennett University. This is an educational prototype for campus vehicle entry, exit and parking records.

## Features
- Student, faculty and staff/logistics vehicle entry.
- Category-wise allocation of the first available bay (39 illustrative bays).
- Manual permission verification for student and staff vehicles.
- Entry/exit timestamps, parking duration, availability and searchable visit history.
- JSON file storage, duplicate entry checks and input validation.
- CMD menu and a simple localhost interface using the Python standard library.

## Run the project
Python 3.9 or newer is required. No third-party libraries are needed.

**CMD:**
```sh
python main.py
```

**Localhost:**
```sh
python web.py
```
Open http://localhost:8000 in your browser. Press Ctrl+C to stop the server. On macOS/Linux use `python3` if needed. Windows users can also double-click the included `.bat` launchers.

Run only one version at a time. The application creates `records.json` when saving its first successful entry. Use fictional records only; the data file is excluded from Git to avoid publishing personal details.

## Source files
| File | Purpose |
| --- | --- |
| `main.py` | CMD menu and input handling |
| `parking.py` | Shared parking logic, validation and JSON storage |
| `web.py` | Basic local HTTP server and web interface |
| `START_CMD.bat` | Windows CMD launcher |
| `START_LOCALHOST.bat` | Windows localhost launcher |

## Demo screenshots
All screenshots use fictional records.

![Vehicle entry](screenshots/01-entry.png)
![Vehicle exit](screenshots/02-exit.png)
![Parking availability](screenshots/03-parking.png)
![Vehicle history](screenshots/04-history.png)

## Team CampusPark
- Raghav Baheti — Team Leader, Vision, Testing and Rectification
- Keshav Kumar Sharma — Backend and Logical Design
- Soumalya Roy — Learning, Idea Development and Testing
- Owaish Khatri — Basic UI

## Limitations and future scope
The application is a single-user prototype with manually checked permissions and illustrative parking zones. It is not connected to university systems. A graphical dashboard, QR passes, faculty reservations and guard networking are potential future extensions, not current features.
