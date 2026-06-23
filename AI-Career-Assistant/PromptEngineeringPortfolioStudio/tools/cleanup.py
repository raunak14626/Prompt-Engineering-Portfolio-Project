import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXTS = ['.py', '.html', '.js', '.css', '.md']

changed = []

for p in ROOT.rglob('*'):
    if p.is_file() and p.suffix in EXTS:
        try:
            text = p.read_text(encoding='utf-8')
        except Exception:
            continue
        lines = text.splitlines()
        out_lines = []
        prev = None
        blank_count = 0
        for line in lines:
            # Trim trailing spaces
            line_r = line.rstrip()
            # Collapse multiple blank lines to single
            if line_r == '':
                blank_count += 1
            else:
                blank_count = 0
            if blank_count > 1:
                continue
            # Remove duplicate consecutive identical lines
            if prev is not None and line_r == prev:
                # keep single occurrence
                continue
            out_lines.append(line_r)
            prev = line_r
        new_text = "\n".join(out_lines) + ("\n" if out_lines and not out_lines[-1].endswith('\n') else "")
        if new_text != text:
            p.write_text(new_text, encoding='utf-8')
            changed.append(str(p.relative_to(ROOT)))

print('Files cleaned:', len(changed))
for c in changed:
    print('-', c)
