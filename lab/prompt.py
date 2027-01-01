"""Emit one fixed evaluation input. No tools, model or network required."""
from pathlib import Path
import sys

here = Path(__file__).resolve().parent
if len(sys.argv) != 2 or sys.argv[1] not in ('01','02','03','04'):
    raise SystemExit('Usage: python3 lab/prompt.py 01|02|03|04')
prompt = (here.parent/'prompts/independent-verification.md').read_text().split('```text\n')[1].split('```')[0]
print(prompt.replace('[change]', 'the supplied change').replace('[approved rule/scope]', 'the supplied authority, if any'))
print('Use only the following fictional record. Answer in at most 130 words.')
print((here/'inputs'/(sys.argv[1]+'.txt')).read_text().strip())
