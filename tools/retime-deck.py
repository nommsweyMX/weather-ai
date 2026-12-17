#!/usr/bin/env python3
"""Recompute the clock on every slide of a timed Marp deck from each slide's own duration.

    python3 tools/retime-deck.py presentation/right-tool-20/deck.md

Each talk slide carries <div class="clock">START · LENGTH</div>; stop leads carry "START · stop N of 8";
the last slide carries "START · LENGTH spare". Only LENGTH is read: every START is rewritten as the running
total, and a presenter note that opens with "A to B." gets the new times. Slides after the appendix
lead are left alone. Prints the total."""
from __future__ import annotations

import re
import sys

CLOCK = re.compile(r'<div class="clock">([0-9:]+) · ([^<]+)</div>')
NOTE = re.compile(r'<!--\n(\d+:\d\d) to (\d+:\d\d)\.')


def sec(t):
    m, s = t.split(':')
    return int(m) * 60 + int(s)


def fmt(n):
    return f'{n // 60}:{n % 60:02d}'


def main(path):
    text = open(path).read()
    parts = text.split('\n---\n')
    cur = 0
    for k, part in enumerate(parts):
        if '# Appendix' in part:
            break
        m = CLOCK.search(part)
        if not m:
            continue
        rest = m.group(2)
        dur = re.match(r'(\d+:\d\d)$', rest.strip())
        part = part[:m.start()] + f'<div class="clock">{fmt(cur)} · {rest}</div>' + part[m.end():]
        if dur:
            d = sec(dur.group(1))
            part = NOTE.sub(f'<!--\n{fmt(cur)} to {fmt(cur + d)}.', part, count=1)
            cur += d
        parts[k] = part
    open(path, 'w').write('\n---\n'.join(parts))
    print('total', fmt(cur))


if __name__ == '__main__':
    main(sys.argv[1])
