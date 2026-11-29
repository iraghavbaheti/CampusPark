# Optional simple localhost interface. No external Python packages required.
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import parse_qs, urlparse
from html import escape
from parking import *


def field(label, name, kind='text'):
    return f'<label>{label}<br><input type="{kind}" name="{name}" required></label><br>'


def page(category='Student', message='', history=None):
    if category not in ZONES:
        category = 'Student'
    options = ''.join(f'<option {"selected" if c == category else ""}>{c}</option>' for c in ZONES)
    form = field('Vehicle number', 'plate')
    if category == 'Student':
        form += field('Enrollment number', 'person_id') + field('Driver name', 'name') + field('Relation with student', 'relation')
    elif category == 'Faculty':
        form += field('Bennett faculty ID', 'person_id') + field('Department', 'department') + field('Faculty name', 'name')
    else:
        form += '<label>Receiving team<br><select name="team">' + ''.join(f'<option>{t}</option>' for t in TEAMS) + '</select></label><br>'
        form += field('Receiving staff ID', 'person_id') + field('Driver name', 'name') + field('Loading / unloading / service details', 'goods')
    form += field('Contact number (10 digits)', 'phone') + field('Total people including driver', 'members', 'number') + field('Destination block', 'destination')
    if category != 'Faculty':
        form += field('Permission email or slip reference', 'permission')
        form += '<label><input type="checkbox" name="verified" value="yes" required> Guard has checked permission</label><br>'
    records = load_records()
    summary = ' | '.join(f'{c}: {len(available_slots(records, c))}/{ZONES[c][1]} free' for c in ZONES)
    active = ''.join('<li>' + escape(r['plate'] + ' - ' + r['category'] + ' - ' + r['slot']) + '</li>' for r in records if not r['exit']) or '<li>No vehicles inside.</li>'
    result = ''
    if history is not None:
        for r in history:
            result += '<p>' + '<br>'.join(escape(str(k)) + ': ' + escape(str(v or '-')) for k, v in r.items()) + '</p><hr>'
        if not result:
            result = '<p>No previous visits.</p>'
    return f'''<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Campus Parking</title>
    <style>body{{font:16px Arial,sans-serif;max-width:700px;margin:25px auto;padding:0 15px;background:#fafafa;color:#222}} section{{background:white;border:1px solid #ccc;padding:15px;margin:12px 0}} input:not([type=checkbox]),select{{width:95%;padding:7px;margin:5px 0 10px;box-sizing:border-box}} button{{padding:8px 14px;background:#174d9b;color:white;border:0;cursor:pointer}} h1,h2{{color:#174d9b}} .msg{{padding:10px;background:#eef3ff}}</style></head><body>
    <h1>Bennett Campus Parking</h1><p>Basic Python project</p><p class="msg">{escape(message)}</p>
    <section><h2>Vehicle entry</h2><form method="get"><label>Category<br><select name="category">{options}</select></label><button>Choose category</button></form>
    <form method="post"><input type="hidden" name="action" value="entry"><input type="hidden" name="category" value="{category}">{form}<button>Record entry</button></form></section>
    <section><h2>Vehicle exit</h2><form method="post"><input type="hidden" name="action" value="exit">{field('Vehicle number','plate')}<button>Record exit</button></form></section>
    <section><h2>View parking</h2><p>{summary}</p><ul>{active}</ul></section>
    <section><h2>Vehicle history</h2><form method="post"><input type="hidden" name="action" value="history">{field('Vehicle number','plate')}<button>Search</button></form>{result}</section></body></html>'''


class Handler(BaseHTTPRequestHandler):
    def send_page(self, content):
        self.send_response(200)
        self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.end_headers()
        self.wfile.write(content.encode('utf-8'))

    def do_GET(self):
        query = parse_qs(urlparse(self.path).query)
        self.send_page(page(query.get('category', ['Student'])[0]))

    def do_POST(self):
        length = int(self.headers.get('Content-Length', 0))
        data = parse_qs(self.rfile.read(length).decode('utf-8'))
        details = {k: v[0].strip() for k, v in data.items()}
        action = details.pop('action', '')
        if action == 'entry':
            self.send_page(page(details.get('category', 'Student'), enter_vehicle(details)))
        elif action == 'exit':
            self.send_page(page(message=exit_vehicle(details.get('plate', ''))))
        elif action == 'history':
            self.send_page(page(history=get_history(details.get('plate', ''))))
        else:
            self.send_page(page(message='Invalid action.'))


if __name__ == '__main__':
    print('Open http://localhost:8000 in your browser. Press Ctrl+C to stop.')
    HTTPServer(('127.0.0.1', 8000), Handler).serve_forever()
