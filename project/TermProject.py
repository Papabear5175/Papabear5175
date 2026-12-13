"""Security Incident Management and Reporting System (educational prototype)."""
import csv
import json
from dataclasses import dataclass, asdict
from datetime import datetime
from pathlib import Path
from uuid import uuid4
from collections import Counter

DATA = Path(__file__).with_name('IncidentRecords.json')
SEVERITIES = ('Low', 'Medium', 'High', 'Critical')
STATUSES = ('Open', 'Investigating', 'Closed')

@dataclass
class Incident:
    incident_id: str
    title: str
    location: str
    description: str
    severity: str
    status: str
    created: str

    def __post_init__(self):
        if not all(isinstance(v, str) and v.strip() for v in asdict(self).values()):
            raise ValueError('All fields must contain text.')
        if self.severity not in SEVERITIES or self.status not in STATUSES:
            raise ValueError('Invalid severity or status.')
        datetime.fromisoformat(self.created)

    def display(self):
        print(f'{self.incident_id} | {self.title} | {self.location} | '
              f'{self.severity} | {self.status} | {self.created}\n  {self.description}')


def load_records(path=DATA):
    if not path.exists():
        return []
    with path.open(encoding='utf-8') as file:
        raw = json.load(file)
    if not isinstance(raw, list):
        raise ValueError('Expected a list of incidents.')
    records = [Incident(**item) for item in raw]
    if len({r.incident_id for r in records}) != len(records):
        raise ValueError('Duplicate incident IDs.')
    return records


def save_records(records, path=DATA):
    temporary = path.with_suffix('.tmp')
    with temporary.open('w', encoding='utf-8') as file:
        json.dump([asdict(r) for r in records], file, indent=2)
    temporary.replace(path)


def required(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print('A value is required.')


def choose(prompt, options):
    while True:
        print(' / '.join(options))
        value = input(prompt).strip().title()
        if value in options:
            return value
        print('Please enter one of the listed choices.')


def create_incident():
    return Incident(uuid4().hex[:12], required('Title: '), required('Location: '),
                    required('Description: '), choose('Severity: ', SEVERITIES),
                    'Open', datetime.now().astimezone().isoformat(timespec='seconds'))


def show_records(records):
    if not records:
        print('No matching incidents.')
    for record in records:
        record.display()


def search_records(records, term):
    return [r for r in records if term.casefold() in ' '.join(asdict(r).values()).casefold()]


def find_incident(records):
    identifier = required('Incident ID: ')
    return next((r for r in records if r.incident_id == identifier), None)


def summarize(records):
    print(f'Total incidents: {len(records)}')
    for field, options in [('severity', SEVERITIES), ('status', STATUSES)]:
        counts = Counter(getattr(r, field) for r in records)
        for option in options:
            print(f'{field.title()} - {option}: {counts[option]}')


def export_csv(records, path=None):
    path = path or DATA.with_name('IncidentReport.csv')
    def safe(value):
        return "'" + value if value.lstrip().startswith(('=', '+', '-', '@')) or value.startswith(('\t', '\r', '\n')) else value
    with path.open('w', newline='', encoding='utf-8') as file:
        writer = csv.DictWriter(file, fieldnames=list(Incident.__dataclass_fields__))
        writer.writeheader()
        for record in records:
            writer.writerow({k: safe(v) for k, v in asdict(record).items()})
    print(f'Exported to {path}')


def main():
    try:
        records = load_records()
    except (OSError, ValueError, TypeError) as error:
        print(f'Cannot load records: {error}. Original file preserved; exiting.')
        return
    while True:
        print('\nSIMRS | Security Incident Management and Reporting System')
        print('1 Add | 2 View | 3 Search | 4 Update | 5 Delete | 6 Summary | 7 Export | 0 Exit')
        try:
            choice = input('Select: ').strip()
            if choice == '0':
                break
            if choice == '1':
                updated = records + [create_incident()]
            elif choice == '2':
                show_records(records); continue
            elif choice == '3':
                show_records(search_records(records, required('Search: '))); continue
            elif choice in ('4', '5'):
                record = find_incident(records)
                if record is None:
                    print('Incident not found.'); continue
                if choice == '4':
                    replacement = asdict(record)
                    replacement['status'] = choose('New status: ', STATUSES)
                    replacement['severity'] = choose('New severity: ', SEVERITIES)
                    updated = [Incident(**replacement) if r is record else r for r in records]
                else:
                    if input('Type DELETE to confirm: ') != 'DELETE':
                        print('Cancelled.'); continue
                    updated = [r for r in records if r is not record]
            elif choice == '6':
                summarize(records); continue
            elif choice == '7':
                export_csv(records); continue
            else:
                print('Invalid menu option.'); continue
            save_records(updated)
            records = updated
            print('Changes saved successfully.')
        except (OSError, ValueError) as error:
            print(f'Operation failed: {error}')
        except (EOFError, KeyboardInterrupt):
            print('\nExiting.'); break


if __name__ == '__main__':
    main()
