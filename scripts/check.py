"""Check the Markdown conventions used by this field manual with Python 3.9+."""
import argparse
import json
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
DOCS = sorted(p for p in ROOT.rglob('*.md') if '.git' not in p.parts)


def headings(text):
    seen = set()
    for heading in re.findall(r'^#+ (.+)$', text, re.M):
        stem = re.sub(r'[^\w -]', '', heading.lower()).replace(' ', '-')
        key, number = stem, 0
        while key in seen:
            number += 1
            key = f'{stem}-{number}'
        seen.add(key)
    return seen


def check_local():
    anchors = {}
    links = []
    errors = []
    urls = set()
    for page in DOCS:
        text = page.read_text(encoding='utf-8')
        if text.count(chr(96) * 3) % 2:
            errors.append(f'{page.name}: unclosed code block')
        prose = re.sub(chr(96) * 3 + r'.*?' + chr(96) * 3, '', text, flags=re.S)
        anchors[page] = headings(prose)
        for target in re.findall(r'\]\(([^)\s]+)\)', prose):
            parsed = urlsplit(target)
            if parsed.scheme == 'https' and parsed.hostname:
                urls.add(target.split('#')[0])
            elif parsed.scheme or parsed.netloc or parsed.path.startswith('/'):
                errors.append(f'Unexpected link: {target}')
            else:
                links.append((page, target, parsed))
    for page, target, parsed in links:
        dest = (page.parent / unquote(parsed.path)).resolve() if parsed.path else page
        if not dest.is_relative_to(ROOT) or not dest.is_file():
            errors.append(f'{page.relative_to(ROOT)}: missing {target}')
        elif parsed.fragment and unquote(parsed.fragment) not in anchors.get(dest, set()):
            errors.append(f'{page.relative_to(ROOT)}: missing anchor {target}')
    prompts = [p for p in (ROOT / 'prompts').glob('*.md') if p.name != 'README.md']
    index = (ROOT / 'prompts/README.md').read_text()
    for prompt in prompts:
        if f']({prompt.name})' not in index:
            errors.append(f'Unlisted prompt: {prompt.name}')
        for marker in (chr(96) * 3 + 'text', '## Practice input', '**Example answer**', '**Reject**'):
            if marker not in prompt.read_text():
                errors.append(f'{prompt.name}: missing {marker}')
    trials = json.loads((ROOT / 'lab/results/practice.json').read_text(encoding='utf-8'))
    names = [row['prompt'] for row in trials]
    if len(names) != len(set(names)):
        errors.append('Duplicate practice record')
    for row in trials:
        name = row['prompt']
        if name not in {p.stem for p in prompts}:
            errors.append(f'Unknown practice record: {name}')
            continue
        rendered = subprocess.check_output(
            [sys.executable, 'lab/practice.py', name], cwd=ROOT, text=True).strip()
        if rendered != row['attempts'][-1]['user_input']:
            errors.append(f'{name}: prompt differs from the latest saved trial. Keep historical inputs intact.')
        if not row['review'] or not all(run['response'] for run in row['attempts']):
            errors.append(f'{name}: missing review or response')
    for case in ('01', '02', '03', '04'):
        rendered = subprocess.check_output(
            [sys.executable, 'lab/prompt.py', case], cwd=ROOT, text=True).strip()
        record = (ROOT / f'lab/results/v2-{case}.txt').read_text()
        if not record.startswith('USER INPUT\n\n' + rendered + '\n\nMODEL ANSWER\n\n'):
            errors.append(f'Case {case} has changed. Preserve prior runs and record the new version.')
    print(f'{len(DOCS)} pages, {len(links)} local links, {len(urls)} public URLs, {len(prompts)} prompts')
    return errors, urls


def check_external(urls):
    errors = []
    for url in sorted(urls):
        check = subprocess.run(
            ['curl', '-q', '--silent', '--show-error', '--location', '--proto', '=https',
             '--max-redirs', '5', '--max-time', '20', '--retry', '1',
             '--output', '/dev/null', '--write-out', '%{http_code}', url],
            capture_output=True, text=True)
        code = check.stdout
        if code in ('401', '403', '429'):
            print(f'::warning::Manual review needed ({code}) {url}')
        elif check.returncode or not code.startswith('2'):
            errors.append(f'Public destination {url} returned {code} (curl {check.returncode})')
        else:
            print(code, url)
    return errors


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--external', action='store_true')
    args = parser.parse_args()
    failures, destinations = check_local()
    if args.external:
        failures.extend(check_external(destinations))
    if failures:
        raise SystemExit('\n'.join(failures))
