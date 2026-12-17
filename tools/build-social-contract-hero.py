#!/usr/bin/env python3
"""Write the Social Contract slide of the 20-minute talk: ground rules for the room, in the hero style.

    python3 tools/build-social-contract-hero.py      # writes presentation/assets/hero-social-contract.svg

Wording is the presenter's (Brad Michael Scalio, 11 Dec 2026); the "try instead" lines are light suggestions."""
from __future__ import annotations

import os
from html import escape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'presentation', 'assets')
TXT = "'Red Hat Text','Helvetica Neue',Arial,sans-serif"
DSP = "'Red Hat Display','Helvetica Neue',Arial,sans-serif"
MONO = "'Red Hat Mono',ui-monospace,monospace"
RED, INK, MUTED, LINE, SOFT, GOOD = '#ee0000', '#151515', '#4d4d4d', '#d2d2d2', '#f2f2f2', '#3d7317'


def t(x, y, s, size=16, weight=400, fill=INK, anchor='start', font=TXT, extra=''):
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}" font-family="{font}"{extra}>{escape(s)}</text>')


def lines(x, y, rows, size=16, gap=None, **kw):
    gap = gap or round(size * 1.35)
    return ''.join(t(x, y + i * gap, r, size, **kw) for i, r in enumerate(rows))


def rule(x, y, w, h, n, head, body, icon):
    b = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#fff" stroke="{INK}" stroke-width="2" rx="10"/>'
    b += f'<circle cx="{x + 34}" cy="{y + 36}" r="20" fill="{RED}"/>' + t(x + 34, y + 43, str(n), 20, 800, '#fff', 'middle', DSP)
    b += t(x + 66, y + 44, head, 23, 800, INK, font=DSP)
    b += t(x + w - 20, y + h - 20, icon, 46, 400, INK, 'end')
    b += lines(x + 24, y + 84, body, 17, 24, fill=MUTED)
    return b


def pair(x, y, be, notbe):
    b = f'<rect x="{x}" y="{y}" width="680" height="58" fill="{SOFT}" rx="8"/>'
    b += t(x + 18, y + 37, 'Be a', 17, 400, MUTED) + t(x + 62, y + 37, be, 21, 800, GOOD, font=DSP)
    b += t(x + 330, y + 37, 'not a', 17, 400, MUTED) + t(x + 378, y + 37, notbe, 21, 800, RED, font=DSP,
                                                         extra=' text-decoration="line-through"')
    return b


def bubble(x, y, said, instead):
    b = f'<path d="M{x} {y} h640 a10 10 0 0 1 10 10 v44 a10 10 0 0 1 -10 10 h-590 l-16 16 l2 -16 h-36 a10 10 0 0 1 -10 -10 v-44 a10 10 0 0 1 10 -10 z" fill="#fff" stroke="{LINE}" stroke-width="2" transform="translate(-10 0)"/>'
    b += t(x + 8, y + 26, f'“{said}”', 18, 700, RED, extra=' text-decoration="line-through"')
    b += t(x + 8, y + 52, f'Try: “{instead}”', 16, 500, GOOD)
    return b


def main():
    b = ''
    # left: four rules, 2 x 2
    w, h, gx, gy, x0, y0 = 372, 248, 24, 24, 60, 162
    rules = [
        ('Say “I”', ['Speak in the first person:', 'your customer, your build,', 'your lesson. Not “they say”.'], '🙋'),
        ('Stop yelling “It’s AI!”', ['Good work is not proof of AI,', 'and using AI is not cheating.', 'Yes, AI experts, this means you.'], '🤖'),
        ('No classholes allowed', ['Professional courtesy to every', 'colleague, every level, every', 'question. Even the obvious ones.'], '🎓'),
        ('“Isn’t SSH a protocol?”', ['Pedantry is welcome.', 'Offline. And outside.', 'Bring a coffee.'], '☕'),
    ]
    for i, (head, body, icon) in enumerate(rules):
        x = x0 + (i % 2) * (w + gx)
        y = y0 + (i // 2) * (h + gy)
        b += rule(x, y, w, h, i + 1, head, body, icon)
    # right: three pairs and the contrarian bubbles
    xr = 860
    b += t(xr, 196, 'Rule 5: the three swaps', 24, 800, INK, font=DSP)
    for i, (be, nb) in enumerate((('conversation', 'audience seeker'), ('collaborator', 'attention hog'), ('supporter', 'contrarian'))):
        b += pair(xr, 214 + i * 70, be, nb)
    b += t(xr, 452, 'Contrarian bingo: lines we leave at the door', 17, 700, MUTED)
    for i, (said, instead) in enumerate((('This won’t work for my customer.', 'What would it take for my customer?'),
                                          ('I don’t see the value.', 'Here’s where I’d look for the value.'),
                                          ('This isn’t a demo.', 'What would make it a demo for my room?'))):
        b += bubble(xr + 10, 470 + i * 84, said, instead)
    # footer band
    b += f'<rect x="60" y="744" width="1480" height="76" fill="{INK}" rx="10"/>'
    b += t(90, 792, 'The right tool at the right time includes us: ask, build, share, and say “I”.', 26, 800, '#fff', font=DSP)
    title = 'Social contract for this room'
    sub = 'Five ground rules so we get a conversation, not an audience. Break one and the next coffee is on you.'
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" width="1600" height="900" font-family="{TXT}">'
           f'<title>{escape(title)}</title>'
           '<rect width="1600" height="900" fill="#fff"/><rect x="0" y="0" width="1600" height="8" fill="#ee0000"/>'
           + t(60, 78, title, 44, 700, font=DSP) + t(60, 116, sub, 21, 400, MUTED) + b
           + f'<line x1="60" y1="858" x2="1540" y2="858" stroke="{LINE}"/>'
           + t(60, 880, 'Ground rules in the presenter’s words. Applies equally to the presenter.', 13, 400, '#8a8d90') + '</svg>')
    with open(os.path.join(OUT, 'hero-social-contract.svg'), 'w') as f:
        f.write(svg)
    print('wrote presentation/assets/hero-social-contract.svg')


if __name__ == '__main__':
    main()
