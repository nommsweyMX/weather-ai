#!/usr/bin/env python3
"""Write the steering graphic of the 20-minute talk: why every global grid sees the steering flow.

    python3 tools/build-steering-hero.py

  presentation/assets/hero-steering.svg         animated (SMIL: the flow moves, the storm rides it)
  presentation/assets/hero-steering-still.svg   the same, no animation (for PowerPoint and print)

An illustration, not model output: the ridge, the track and the sizes are typical values, not Simon's
analysis. The grid window is ~7 grid lengths (Skamarock 2004, MWR), the same rule as hero-eyewall.svg.
Native grids: AIFS ~31 km (N320, arXiv 2406.01465), AIGFS 0.25 deg, GFS ~13 km, IFS ~9 km, HAFS-A 2 km nest."""
from __future__ import annotations

import os
from html import escape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'presentation', 'assets')
TXT = "'Red Hat Text','Helvetica Neue',Arial,sans-serif"
DSP = "'Red Hat Display','Helvetica Neue',Arial,sans-serif"
RED, INK, MUTED, LINE, SOFT = '#ee0000', '#151515', '#4d4d4d', '#d2d2d2', '#f2f2f2'
AI, PHYS, GOOD, FLOW = '#5e40be', '#c46100', '#3d7317', '#0066cc'

KM = 0.235          # px per km in the map panel (940 px ~ 4,000 km)
WINDOW = 7          # effective resolution ~ 7 grid lengths


def t(x, y, s, size=16, weight=400, fill=INK, anchor='start', font=TXT):
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}" font-family="{font}">{escape(s)}</text>')


def lines(x, y, rows, size=16, gap=None, **kw):
    gap = gap or round(size * 1.35)
    return ''.join(t(x, y + i * gap, r, size, **kw) for i, r in enumerate(rows))


TRACK = 'M 930 640 C 760 650 560 640 420 590 C 300 545 240 470 230 360'
STREAMS = [
    'M 1000 690 C 760 700 520 690 380 630 C 240 570 170 470 170 330 C 170 230 260 190 360 180',
    'M 1000 640 C 780 650 560 640 420 590 C 300 545 240 470 230 360 C 225 270 300 235 390 228',
    'M 1000 590 C 800 600 600 590 470 545 C 360 505 300 440 295 370 C 292 300 350 275 420 270',
]


def steering(animated: bool) -> str:
    b = ''
    # map panel
    b += f'<rect x="60" y="160" width="960" height="640" fill="#f5f9fd" stroke="{LINE}" stroke-width="1.5"/>'
    # ridge contours
    for rx, ry, op in ((290, 140, .35), (210, 100, .5), (130, 62, .7)):
        b += f'<ellipse cx="700" cy="320" rx="{rx}" ry="{ry}" fill="none" stroke="#8a8d90" stroke-width="1.5" opacity="{op}"/>'
    b += t(700, 332, 'H', 44, 900, INK, 'middle', DSP)
    b += t(700, 368, 'subtropical ridge', 16, 700, MUTED, 'middle')
    # streamlines
    for i, d in enumerate(STREAMS):
        b += f'<path d="{d}" fill="none" stroke="{FLOW}" stroke-width="3" stroke-linecap="round" stroke-dasharray="18 14" opacity=".75">'
        if animated:
            b += f'<animate attributeName="stroke-dashoffset" from="0" to="-64" dur="{1.6 + .2 * i:.1f}s" repeatCount="indefinite"/>'
        b += '</path>'
    b += t(990, 725, 'steering flow', 16, 700, FLOW, 'end')
    b += t(990, 746, 'carries the storm', 15, 400, FLOW, 'end')
    # observed-style track (dotted) and the storm with its grid window
    b += f'<path d="{TRACK}" fill="none" stroke="{INK}" stroke-width="2" stroke-dasharray="2 7" stroke-linecap="round"/>'
    win = WINDOW * 28 * KM          # 28 km AI grid: window ~196 km
    eye = 30 * KM                   # eyewall ~30 km across
    storm = (f'<rect x="{-win / 2:.1f}" y="{-win / 2:.1f}" width="{win:.1f}" height="{win:.1f}" fill="{AI}" fill-opacity=".10" stroke="{AI}" stroke-width="2"/>'
             f'<circle r="{max(eye / 2, 3.5):.1f}" fill="{RED}"/>'
             f'<path d="M -16 -4 A 16 16 0 0 1 6 -15 M 16 4 A 16 16 0 0 1 -6 15" fill="none" stroke="{RED}" stroke-width="3" stroke-linecap="round"/>')
    if animated:
        b += (f'<g>{storm}<animateMotion path="{TRACK}" dur="9s" repeatCount="indefinite" keyPoints="0;1" keyTimes="0;1" calcMode="linear"/></g>')
    else:
        b += f'<g transform="translate(420 590)">{storm}</g>'
    # callouts (fixed)
    b += f'<rect x="80" y="600" width="270" height="110" fill="#fff" stroke="{AI}" stroke-width="1.5" rx="6"/>'
    b += lines(96, 628, ['Purple box: the 28 km AI grid', 'window, about 200 km across.', 'Red dot: the eyewall, about', '30 km. It fits inside one window.'], 15, 20, fill=INK)
    # ridge-size bracket
    b += f'<line x1="{640 - 1500 * KM:.0f}" y1="190" x2="{640 + 1500 * KM:.0f}" y2="190" stroke="{INK}" stroke-width="1.5" marker-start="url(#ar)" marker-end="url(#ar)"/>'
    b += t(640, 182, 'about 3,000 km: some 15 AI grid windows wide', 15, 700, INK, 'middle')
    # scale bar
    b += f'<line x1="740" y1="785" x2="{740 + 1000 * KM:.0f}" y2="785" stroke="{INK}" stroke-width="3"/>'
    b += t(740 + 500 * KM, 778, '1,000 km', 13, 700, INK, 'middle')

    # right panel: who sees what
    x0 = 1060
    b += t(x0, 186, 'What each grid can see', 22, 700, INK, font=DSP)
    b += t(x0, 210, 'window ≈ 7 grid lengths', 14, 400, MUTED)
    rows = [('AI grids (AIFS, AIGFS)', '~28 km', AI, 196), ('GFS (physics)', '~13 km', PHYS, 91),
            ('IFS (physics)', '~9 km', PHYS, 63), ('HAFS-A nest (physics)', '2 km', PHYS, 14)]
    y = 250
    b += t(x0 + 250, y, 'Steering', 14, 700, MUTED, 'middle') + t(x0 + 380, y, 'Eyewall', 14, 700, MUTED, 'middle')
    b += t(x0 + 250, y + 17, '~3,000 km', 12, 400, MUTED, 'middle') + t(x0 + 380, y + 17, '~30 km', 12, 400, MUTED, 'middle')
    for i, (name, dx, col, w) in enumerate(rows):
        yy = y + 58 + i * 62
        b += f'<rect x="{x0 - 10}" y="{yy - 30}" width="490" height="54" fill="{SOFT if i % 2 == 0 else "#fff"}"/>'
        b += f'<rect x="{x0}" y="{yy - 18}" width="8" height="30" fill="{col}"/>'
        b += t(x0 + 18, yy - 2, name, 15, 700, INK) + t(x0 + 18, yy + 16, f'grid {dx} · window ~{w} km', 13, 400, MUTED)
        b += t(x0 + 250, yy + 6, 'sees it', 16, 700, GOOD, 'middle')
        ok = w <= 30
        b += t(x0 + 380, yy + 6, 'sees it' if ok else 'averaged away', 16, 700, GOOD if ok else RED, 'middle')
    yb = 560
    b += f'<rect x="{x0 - 10}" y="{yb}" width="490" height="190" fill="{INK}"/>'
    b += lines(x0 + 10, yb + 38, ['So a finer grid cannot be', 'why AI won the track.'], 24, 30, weight=700, fill='#fff', font=DSP)
    b += lines(x0 + 10, yb + 112, ['All four global models see the steering.',
                                   'The difference is how well each predicts',
                                   'how that flow changes over 3 to 5 days.'], 16, 22, fill='#fff')
    foot = ('Illustration, not model output: ridge, track and sizes are typical, not Simon\'s analysis. Window ≈ 7Δx: Skamarock (2004), MWR. '
            'Native grids: AIFS ~31 km (N320), AIGFS 0.25°, GFS ~13 km, IFS ~9 km, HAFS-A 2 km nest.')
    title = 'Steering is big enough for every grid. The eyewall is not.'
    sub = 'A hurricane is carried by the flow around a ridge thousands of kilometres wide. Every global model, AI or physics, resolves that flow.'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" width="1600" height="900" font-family="{TXT}">'
            f'<title>{escape(title)}</title>'
            '<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#151515"/></marker></defs>'
            '<rect width="1600" height="900" fill="#fff"/><rect x="0" y="0" width="1600" height="8" fill="#ee0000"/>'
            + t(60, 78, title, 44, 700, font=DSP) + t(60, 116, sub, 21, 400, MUTED) + b
            + f'<line x1="60" y1="858" x2="1540" y2="858" stroke="{LINE}"/>' + t(60, 880, foot, 13, 400, '#8a8d90') + '</svg>')


def main():
    for name, svg in (('hero-steering.svg', steering(True)), ('hero-steering-still.svg', steering(False))):
        with open(os.path.join(OUT, name), 'w') as f:
            f.write(svg)
        print('wrote', os.path.join('presentation', 'assets', name))


if __name__ == '__main__':
    main()
