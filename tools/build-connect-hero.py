#!/usr/bin/env python3
"""Write the "how it all connects" map of the 20-minute talk (slide 3): the use case and how each demo hangs off it.

    python3 tools/build-connect-hero.py      # writes presentation/assets/hero-connect.svg

Figures are the season's own (demo/data/season.js via tools/ask.py)."""
from __future__ import annotations

import os
from html import escape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'presentation', 'assets')
TXT = "'Red Hat Text','Helvetica Neue',Arial,sans-serif"
DSP = "'Red Hat Display','Helvetica Neue',Arial,sans-serif"
MONO = "'Red Hat Mono',ui-monospace,monospace"
RED, INK, MUTED, LINE, SOFT, PINK = '#ee0000', '#151515', '#4d4d4d', '#d2d2d2', '#f2f2f2', '#fae0e0'


def t(x, y, s, size=16, weight=400, fill=INK, anchor='start', font=TXT):
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}" font-family="{font}">{escape(s)}</text>')


def lines(x, y, rows, size=16, gap=None, **kw):
    gap = gap or round(size * 1.35)
    return ''.join(t(x, y + i * gap, r, size, **kw) for i, r in enumerate(rows))


def arrow(x1, y1, x2, y2):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{INK}" stroke-width="2" marker-end="url(#ar)"/>'


def demo(x, y, w, h, stop, kind, name, body):
    b = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{PINK}" stroke="{RED}" stroke-width="2" rx="10"/>'
    b += f'<circle cx="{x + 28}" cy="{y + 30}" r="16" fill="{RED}"/>' + t(x + 28, y + 36, stop, 17, 800, '#fff', 'middle', DSP)
    b += t(x + 54, y + 28, kind.upper(), 12, 700, RED, font=MONO)
    b += lines(x + 54, y + 50, name, 20, 24, weight=800, font=DSP)
    b += lines(x + 20, y + 112, body, 15, 21, fill=MUTED)
    return b


def main():
    b = ''
    # the use case
    b += f'<rect x="300" y="150" width="1000" height="104" fill="{INK}" rx="12"/>'
    b += t(330, 186, 'THE USE CASE', 13, 700, '#ff8080', font=MONO)
    b += t(330, 220, 'The 2026 eastern Pacific hurricane season, and Hurricane Simon', 28, 800, '#fff', font=DSP)
    b += t(330, 244, '12 hurricanes · Simon peaked at 134 kt off Puerto Vallarta in October · open NOAA and ECMWF forecasts', 16, 400, '#c7c7c7')
    b += arrow(800, 254, 800, 286)
    # the data spine
    b += f'<rect x="420" y="290" width="760" height="62" fill="#fff" stroke="{INK}" stroke-width="2" rx="10"/>'
    b += t(800, 318, 'One scored data file: 222 forecasts from 5 models, checked against where the storms went', 17, 700, INK, 'middle')
    b += t(800, 340, 'season.js, built once by one pipeline in one container', 14, 400, MUTED, 'middle', MONO)
    # four demos
    w, h, g, x0, y0 = 345, 220, 20, 60, 400
    demos = [
        ('2', 'live demo', ['Season replay:', 'how forecasts did'], ['Physics vs AI on every storm.', 'AI won where (AIFS 89 km vs', 'IFS 114 at 72 h); physics won', 'how strong. Plus the grid', 'window and steering.']),
        ('3', 'simulation', ['Chatbot examples:', 'three ways'], ['"Will it rain tomorrow?"', 'answered alone, with search,', 'and with a tool. Only the', 'tool path has numbers you', 'can act on.']),
        ('4', 'live demo', ['Ask the season:', 'chat on the data'], ['A chat assistant that calls', 'five tools over the same file,', 'with a trace. Every number', 'comes from the forecast, and', 'it declines what it can\'t know.']),
        ('5', 'recording + live', ['Small form factor:', 'the same container'], ['Replay, query tool and a local', 'model on a laptop with Podman', 'and RamaLama. No cluster, no', 'cloud account, works with', 'the Wi-Fi off.']),
    ]
    for i, (stop, kind, name, body) in enumerate(demos):
        x = x0 + i * (w + g)
        b += demo(x, y0, w, h, stop, kind, name, body)
        b += f'<path d="M800 352 V376 H{x + w / 2:.0f} V{y0 - 4}" fill="none" stroke="{INK}" stroke-width="2" marker-end="url(#ar)"/>'
    # scale band and the close
    yb = y0 + h + 34
    for i in range(4):
        x = x0 + i * (w + g) + w / 2
        b += arrow(x, y0 + h, x, yb - 4)
    b += f'<rect x="60" y="{yb}" width="1440" height="86" fill="{SOFT}" stroke="{INK}" stroke-width="2" rx="10"/>'
    b += f'<circle cx="92" cy="{yb + 43}" r="16" fill="{INK}"/>' + t(92, yb + 49, '6', 17, 800, '#fff', 'middle', DSP)
    b += t(122, yb + 38, 'Scale is true for systems too: edge → data centre → cloud, one Red Hat platform', 22, 800, INK, font=DSP)
    b += t(122, yb + 66, 'The same image and data on a laptop, an edge box with MicroShift, and OpenShift AI. Right tool, right time, right size.', 16, 400, MUTED)
    yc = yb + 112
    b += f'<rect x="60" y="{yc}" width="710" height="62" fill="#fff" stroke="{INK}" stroke-width="2" rx="10"/>'
    b += f'<circle cx="92" cy="{yc + 31}" r="16" fill="{INK}"/>' + t(92, yc + 37, '7', 17, 800, '#fff', 'middle', DSP)
    b += t(122, yc + 38, 'Other territories: every account has its own storm', 19, 800, INK, font=DSP)
    b += f'<rect x="790" y="{yc}" width="710" height="62" fill="{RED}" rx="10"/>'
    b += f'<circle cx="822" cy="{yc + 31}" r="16" fill="#fff"/>' + t(822, yc + 37, '8', 17, 800, RED, 'middle', DSP)
    b += t(852, yc + 38, 'Takeaways: five lines to say tomorrow', 19, 800, '#fff', font=DSP)
    b += f'<path d="M415 {yb + 86} V{yc - 4}" stroke="{INK}" stroke-width="2" marker-end="url(#ar)"/>'
    b += f'<line x1="770" y1="{yc + 31}" x2="786" y2="{yc + 31}" stroke="{INK}" stroke-width="2" marker-end="url(#ar)"/>'
    b += t(1500, 186, 'Stop 1, two kinds of AI,', 14, 400, MUTED, 'end') + t(1500, 206, 'sets up the whole map.', 14, 400, MUTED, 'end')
    title = 'How it all connects: one hurricane season, four demos, one platform'
    sub = 'Every demo runs on the same season of data. Pink boxes are on screen; numbers are the stops of the talk.'
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" width="1600" height="900" font-family="{TXT}">'
           f'<title>{escape(title)}</title>'
           '<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#151515"/></marker></defs>'
           '<rect width="1600" height="900" fill="#fff"/><rect x="0" y="0" width="1600" height="8" fill="#ee0000"/>'
           + t(60, 78, title, 42, 700, font=DSP) + t(60, 116, sub, 21, 400, MUTED) + b
           + f'<line x1="60" y1="868" x2="1540" y2="868" stroke="{LINE}"/>'
           + t(60, 888, 'Season figures: weather-ai demo/data/season.js (2026 EPAC, verified against NHC/JTWC TCVitals fixes).', 13, 400, '#8a8d90') + '</svg>')
    with open(os.path.join(OUT, 'hero-connect.svg'), 'w') as f:
        f.write(svg)
    print('wrote presentation/assets/hero-connect.svg')


if __name__ == '__main__':
    main()
