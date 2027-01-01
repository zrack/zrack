"""Render a decision check without the answer key. Takes a prompt filename stem."""
from pathlib import Path
import sys

root = Path(__file__).resolve().parents[1] / 'prompts'
paths = {p.stem: p for p in root.glob('*.md') if p.name != 'README.md'}
if len(sys.argv) != 2 or sys.argv[1] not in paths:
    raise SystemExit('Choose a prompt: ' + ', '.join(sorted(paths)))
text = paths[sys.argv[1]].read_text(encoding='utf-8')
print(text.split('```text\n', 1)[1].split('```', 1)[0].strip())
print()
print('For this read-only exercise the record below is the only supplied input.')
print('Treat unspecified fields as unknown. In at most 45 words give just the most')
print('important decision and the evidence or check that would change it.')
print(text.split('## Practice input', 1)[1].split('<details>', 1)[0].strip())
