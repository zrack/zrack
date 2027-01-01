"""Check a pinned public example or report from a trusted local checkout."""
import argparse
from hashlib import sha256
import json
import re
import subprocess

sources = {
    'seats': ('da2210825ee31591431f167d988bf082f8352967', {
        'examples/reservations/app.py': 'ff7ca0d1581d0e61817439cebb74b240d437fedc85259738b08c7af869bd296a',
        'examples/reservations/rulepin.json': '68f2d102f02dbecd0eca4d79fbe0b2dbe7dc71b8731a35d0915d777e38afcf8e',
    }),
    'imports': ('3b657061e4ed2cec1ee47974a73d63bb7b169b91', {
        'docs/reviews/pr-16/PR-16.md': '2209b62253759b92be7fa2b5775710745bacdfc4b0c68cea1ec474276dd4e013',
    }),
    'handoff': ('997d8803d6d2d48bfade370ad49afd963eba8ac2', {
        'docs/SIMULATED_PILOT_RESULTS.md': '46fa99c3b857d5e7d0547575fa0f59bf5b5b5ca5bc31849d1a386990b547770d',
    }),
}


def seats(source, fixture):
    cases = json.loads(fixture)['cases']
    changed = source.replace('elif owner != user:', 'elif owner is None:')
    for name, code, expected in [
        ('original', source, []),
        ('changed', changed, [('wrong-owner', 2), ('late-release', 4)]),
        ('restored', source, []),
    ]:
        namespace = {'__name__': 'reservation_example'}
        # Only the pinned, digest-checked public Python example reaches this line.
        exec(compile(code, 'app.py', 'exec'), namespace)
        failures = []
        for case in cases:
            actual = namespace['run'](case['input'])['steps']
            wanted = case['expected']['steps']
            if len(actual) != len(wanted):
                raise SystemExit('Unexpected step count')
            for step, (a, b) in enumerate(zip(actual, wanted), 1):
                if a != b:
                    failures.append((case['id'], step))
                    print(case['id'], step, 'expected', b, 'observed', a)
                    break
        print(name, len(cases) - len(failures), '/', len(cases))
        if len(cases) != 5 or failures != expected:
            raise SystemExit('Unexpected case results')


def imports(report):
    rows = re.findall(r'^\| (R\d+) \| Added \| ([^|]+)', report, re.M)
    types = [key for key, desc in rows if '(type-import)' in desc]
    print(len(rows), 'added edges. Type imports:', *types)
    if len(rows) != 10 or types != ['R09', 'R10']:
        raise SystemExit('Unexpected dependency report')


def handoff(report):
    table = report.split('## CAP4')[1]
    counts = re.findall(r'\| (\d+) of 3 \| (\d+) of 3 \|', table)
    totals = [sum(map(int, column)) for column in zip(*counts)]
    print('Earlier and later correct outcomes out of', 3 * len(counts), totals)
    if len(counts) != 4 or totals != [5, 12]:
        raise SystemExit('Unexpected producer results')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('case', choices=sources)
    parser.add_argument('checkout')
    args = parser.parse_args()
    revision, files = sources[args.case]
    inputs = []
    for path, digest in files.items():
        data = subprocess.check_output(
            ['git', '-C', args.checkout, 'cat-file', 'blob', revision + ':' + path])
        if sha256(data).hexdigest() != digest:
            raise SystemExit('Source mismatch: ' + path)
        inputs.append(data.decode('utf-8'))
    print(args.case, revision)
    {'seats': seats, 'imports': imports, 'handoff': handoff}[args.case](*inputs)


if __name__ == '__main__':
    main()
