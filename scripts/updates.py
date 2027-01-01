"""Keep the profile's three most recent entries in sync with UPDATES.md."""
from datetime import date
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
PROFILE = ROOT / 'README.md'


def refreshed(profile, archive):
    entries = [line for line in archive.splitlines() if line.startswith('- ')]
    dates = []
    for line in entries:
        match = re.fullmatch(r'- (\d{4}-\d\d-\d\d) · .*\[.+?\]\(.+?\).*', line)
        if not match:
            raise ValueError('Expected a date and a link in ' + line)
        dates.append(date.fromisoformat(match[1]))
    if len(entries) < 3 or sorted(dates, reverse=True) != dates or len(set(entries)) != len(entries):
        raise ValueError('Keep at least three distinct updates, newest first')
    start, end = '<!-- latest:start -->', '<!-- latest:end -->'
    if profile.count(start) != 1 or profile.count(end) != 1 or profile.index(start) >= profile.index(end):
        raise ValueError('Check the profile update markers')
    return (profile.split(start)[0] + start + '\n' + '\n'.join(entries[:3]) +
            '\n' + end + profile.split(end)[1])


if __name__ == '__main__':
    profile = PROFILE.read_text(encoding='utf-8')
    expected = refreshed(profile, (ROOT / 'UPDATES.md').read_text(encoding='utf-8'))
    if sys.argv[1:] == ['--check']:
        if expected != profile:
            raise SystemExit('Run python3 scripts/updates.py to refresh the profile')
    elif sys.argv[1:]:
        raise SystemExit('Usage: python3 scripts/updates.py [--check]')
    elif expected != profile:
        PROFILE.write_text(expected, encoding='utf-8')
