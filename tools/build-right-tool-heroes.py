#!/usr/bin/env python3
"""Write the two full-slide graphics of the 20-minute "Right tool, right time" talk.

    python3 tools/build-right-tool-heroes.py            # writes presentation/assets/hero-route20.svg and hero-scale.svg

Same 1600x900 layout and Red Hat palette as the other hero-*.svg files. Every figure on them is one the
talk already sources: season numbers from demo/data/season.js, platform minimums from the Red Hat docs
cited on the deck's hardware slide, the observation count from ECMWF's AIFS model card."""
from __future__ import annotations

import os
from html import escape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'presentation', 'assets')
TXT = "'Red Hat Text','Helvetica Neue',Arial,sans-serif"
DSP = "'Red Hat Display','Helvetica Neue',Arial,sans-serif"
MONO = "'Red Hat Mono',ui-monospace,monospace"
RED, INK, MUTED, LINE, SOFT, PINK = '#ee0000', '#151515', '#4d4d4d', '#d2d2d2', '#f2f2f2', '#fae0e0'
AI, PHYS = '#5e40be', '#c46100'
STOPS = [
    ('1', 'Two kinds of AI', '2:15', 'Forecast models vs', 'chat assistants', 'Slides', False),
    ('2', 'Forecast AI, live', '5:00', 'Replay Simon, grid', 'window, steering', 'Live demo', True),
    ('3', 'Chatbot examples', '2:00', 'Three ways a chat', 'assistant answers', 'Simulation', True),
    ('4', 'Chatbot + data', '2:45', 'Same question, with', 'the season loaded', 'Live demo', True),
    ('5', 'Small form factor', '2:00', 'Laptop, desk node,', 'edge box', 'Recording + live', True),
    ('6', 'Scale = systems', '2:45', 'Right tool, right', 'time, right size', 'Slides', False),
    ('7', 'Other territories', '1:15', 'Fed Civ, LEJ,', 'Financials, DoD', 'Discovery ideas', False),
    ('8', 'Takeaways', '0:45', 'Five lines to', 'say tomorrow', 'Slides', False),
]


def t(x, y, s, size=16, weight=400, fill=INK, anchor='start', font=TXT):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" font-family="{font}">{escape(s)}</text>'


def lines(x, y, rows, size=16, gap=None, **kw):
    gap = gap or round(size * 1.32)
    return ''.join(t(x, y + i * gap, r, size, **kw) for i, r in enumerate(rows))


def rect(x, y, w, h, fill='#fff', stroke=LINE, sw=1.5, rx=0):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" rx="{rx}"/>'


def frame(title, sub, body, foot):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" width="1600" height="900" font-family="{TXT}">'
            f'<title>{escape(title)}</title>'
            '<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#151515"/></marker></defs>'
            '<rect width="1600" height="900" fill="#fff"/><rect x="0" y="0" width="1600" height="8" fill="#ee0000"/>'
            + t(60, 78, title, 44, 700, font=DSP) + t(60, 116, sub, 21, 400, MUTED) + body
            + f'<line x1="60" y1="858" x2="1540" y2="858" stroke="{LINE}"/>' + t(60, 880, foot, 13, 400, '#8a8d90') + '</svg>')



def stop_box(stop, x, y0, w, clock):
    """One stop of the route, as drawn on hero-route20.svg (also written alone as stop-N.svg)."""
    n, name, mins, a, c, kind, demo = stop
    b = rect(x, y0, w, 250, PINK if demo else '#fff', RED if demo else LINE, 2 if demo else 1.5)
    b += f'<circle cx="{x + 26}" cy="{y0 + 30}" r="16" fill="{RED if demo else INK}"/>' + t(x + 26, y0 + 36, n, 17, 700, '#fff', 'middle')
    b += t(x + w - 14, y0 + 37, mins, 18, 700, RED if demo else INK, 'end', MONO)
    words = name.split(' ')
    nm = [name] if len(name) <= 15 else [' '.join(words[:len(words) // 2 + (len(words) % 2)]), ' '.join(words[len(words) // 2 + (len(words) % 2):])]
    b += lines(x + 14, y0 + 82, nm, 20, 25, weight=700, font=DSP)
    b += lines(x + 14, y0 + 150, [a, c], 15, 20, fill=MUTED)
    b += t(x + 14, y0 + 228, kind, 13, 700, RED if demo else MUTED)
    mm = int(clock); ss = int(round((clock - mm) * 60))
    b += t(x + 14, y0 + 278, f'starts {mm}:{ss:02d}', 13, 400, MUTED, font=MONO)
    return b


def stop_svgs():
    """stop-1.svg ... stop-8.svg: each stop's box alone, for the breadcrumb on its section title slide."""
    out, clock = {}, 1.0
    for s in STOPS:
        body = stop_box(s, 6, 6, 170, clock).replace(f'fill="{MUTED}" text-anchor="start" font-family="{MONO}">starts', 'fill="#c7c7c7" text-anchor="start" font-family="' + MONO + '">starts')
        out[f'stop-{s[0]}.svg'] = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 182 296" width="182" height="296" font-family="{TXT}">'
                                   f'<title>Stop {s[0]} of 8: {escape(s[1])}</title>{body}</svg>')
        m, sec = s[2].split(':'); clock += int(m) + int(sec) / 60
    return out

def route():
    stops = STOPS
    w, g, x0, y0 = 170, 15, 60, 190
    b = ''
    clock = 1.0
    for i, (n, name, mins, a, c, kind, demo) in enumerate(stops):
        x = x0 + i * (w + g)
        b += stop_box(stops[i], x, y0, w, clock)
        m, s = mins.split(':'); clock += int(m) + int(s) / 60
        if i < len(stops) - 1:
            b += f'<line x1="{x + w + 1}" y1="{y0 + 125}" x2="{x + w + g - 1}" y2="{y0 + 125}" stroke="#151515" stroke-width="2" marker-end="url(#ar)"/>'
    # the question bar
    b += rect(60, 520, 1480, 120, INK, INK)
    b += t(90, 568, 'One question carries the whole talk', 16, 700, '#ff8a8a')
    b += t(90, 612, '“Will it rain tomorrow?”  Which AI answers it, with which data, on which box, for which decision?', 26, 700, '#fff', font=DSP)
    # three columns: what / why / how
    cols = [('What it is', 'Two different AIs: one predicts the atmosphere, one predicts words.', 'The second is only as good as the first one it can reach.'),
            ('Why it matters', 'Customers buy “AI” as one thing. Picking the wrong one for the job', 'costs trust, money and, in a storm, time.'),
            ('How an account SA shows it', 'Run the same question three ways in front of the customer,', 'on a laptop, then name where it runs in their estate.')]
    for i, (h, l1, l2) in enumerate(cols):
        x = 60 + i * 500
        b += f'<rect x="{x}" y="680" width="480" height="6" fill="{RED}"/>' + t(x, 718, h, 19, 700, font=DSP) + lines(x, 748, [l1, l2], 15, 21, fill=MUTED)
    b += t(1540, 160, 'Pink = live or simulated demo · 1:00 open (title, route, map) · 18:45 of content · 0:15 spare', 14, 400, MUTED, 'end')
    return frame('Twenty minutes: two kinds of AI, one right tool at a time',
                 'Eight stops in the order of the talk, with the clock. Four of them are on screen as demos.', b,
                 'Will it rain tomorrow? Forecasting the Storm · weather-ai talk-20 · demos: season replay, season simulation, Ask the season chat, laptop session. Times are targets; if a demo runs long, cut the four-rungs slide in stop 6.')


def scale():
    b = ''
    # top: the atmosphere's three scales
    b += t(60, 168, 'IN THE ATMOSPHERE: THE SCALE OF WHAT YOU PREDICT PICKS THE TOOL', 15, 700, MUTED)
    rows = [('Steering flow', 'thousands of km · days', 'Global AI grid, ~28 km', 'AIFS 89 km mean track error at 72 h', '#2c6e8f'),
            ('Inner core', 'tens of km · hours', 'Physics nest, ~2 km (HAFS)', 'HAFS-A −5 kt bias at 48 h; AI −30 to −41', RED),
            ('Tornado', 'hundreds of m · minutes', 'Radar, 3 km model, a forecaster', 'a different tool and a person on duty', '#9a6a1f')]
    for i, (n, sc, tool, ev, col) in enumerate(rows):
        x = 60 + i * 500
        b += rect(x, 184, 480, 150, '#fff', col, 2, 10) + f'<rect x="{x}" y="184" width="8" height="150" fill="{col}" rx="4"/>'
        b += t(x + 26, 220, n, 22, 700, font=DSP) + t(x + 26, 244, sc, 14, 400, MUTED)
        b += t(x + 26, 282, tool, 16, 700) + t(x + 26, 308, ev, 14, 400, MUTED)
    b += f'<line x1="800" y1="342" x2="800" y2="380" stroke="#151515" stroke-width="2.5" marker-end="url(#ar)"/>'
    b += t(818, 368, 'the same rule holds for systems and solutions', 15, 700, RED)
    # bottom: four platform footprints
    b += t(60, 408, 'IN YOUR SYSTEMS: THE SCALE OF THE DATA AND THE DECISION PICKS THE FOOTPRINT', 15, 700, MUTED)
    tiers = [
        ('Laptop', 'one storm, one analyst', ['Season archive: 0.6 MB', 'AIFS weights: ~1 GB', 'Small chat model + tools'], 'RHEL or Podman Desktop,', 'UBI container, RamaLama', 'Is this worth a look?'),
        ('Desk-side node', 'their storm, their sites', ['Their region, their assets', 'Same container image', 'Six commands to a URL'], 'OpenShift Local or', 'single-node OpenShift', 'Does it fit our plan?'),
        ('Cluster', 'every cycle, many users', ['~60 M observations feed', 'each upstream analysis', 'Forecast + language models'], 'OpenShift AI: KServe and', 'vLLM behind MaaS', 'Run it every day, metered'),
        ('Edge', 'the link fails at landfall', ['Last forecast cached', 'Local alerts and map', '2 cores, 2 GB minimum'], 'MicroShift, disconnected', 'install, oc-mirror', 'Act where you are'),
    ]
    w = 357
    for i, (n, sub, facts, p1, p2, dec) in enumerate(tiers):
        x = 60 + i * (w + 17)
        hi = i == 0
        b += rect(x, 424, w, 330, PINK if hi else '#fff', RED if hi else LINE, 2 if hi else 1.5)
        b += t(x + 20, 462, n, 24, 700, font=DSP) + t(x + 20, 486, sub, 15, 400, MUTED)
        b += lines(x + 20, 524, ['• ' + f for f in facts], 15, 22)
        b += f'<line x1="{x + 20}" y1="606" x2="{x + w - 20}" y2="606" stroke="{LINE}"/>'
        b += t(x + 20, 632, 'Red Hat', 13, 700, RED) + lines(x + 20, 656, [p1, p2], 15, 21, weight=700)
        b += t(x + 20, 728, 'Decision: ' + dec, 15, 400, MUTED)
        if i < 3:
            b += f'<line x1="{x + w + 1}" y1="590" x2="{x + w + 16}" y2="590" stroke="#151515" stroke-width="2" marker-end="url(#ar)"/>'
    b += t(1540, 408, 'pink = what you can show tomorrow', 14, 400, RED, 'end')
    b += rect(60, 776, 1480, 64, INK, INK) + t(90, 816, 'Right tool, right time, right size: match the model to the scale of the question, and the platform to where the decision is made.', 20, 700, '#fff', font=DSP)
    return frame('Scale picks the tool, in the sky and in the data centre',
                 'A grid only sees what is many times wider than its spacing. A platform only helps the decision it sits next to.', b,
                 'Season figures: weather-ai demo/data/season.js (2026 EPAC, 145 same cases at 72 h). ~60 M observations: ECMWF AIFS model card. Minimums: Red Hat MicroShift and OpenShift Local docs.')


def main():
    os.makedirs(OUT, exist_ok=True)
    for name, svg in [('hero-route20.svg', route()), ('hero-scale.svg', scale())] + sorted(stop_svgs().items()):
        with open(os.path.join(OUT, name), 'w', encoding='utf-8') as f:
            f.write(svg)
        print('wrote', os.path.join('presentation', 'assets', name))


if __name__ == '__main__':
    main()
