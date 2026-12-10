#!/usr/bin/env python3
"""Write the two animated full-slide graphics of the 20-minute talk, each in an animated and a still version.

    python3 tools/build-animated-heroes.py

  presentation/assets/hero-eyewall.svg         the grid window: an idealized hurricane seen by a 28, 13, 9 and 2 km grid (animated)
  presentation/assets/hero-eyewall-still.svg   the same, no animation (for PowerPoint and print)
  presentation/assets/hero-zoomout.svg         zoom out from the two kinds of AI to Red Hat at the edge, data centre and cloud (animated)
  presentation/assets/hero-zoomout-still.svg   the same, no animation

The animations are SMIL inside the SVG, so they play wherever the SVG is shown as an image in a browser
(the Marp slides, GitHub, any web page) with no script. PowerPoint gets the still versions.

The hurricane is an idealized modified Rankine vortex (134 kt peak, Simon's observed peak, at a 15 km
radius of maximum wind), averaged as wind vectors over each grid box. Its numbers illustrate the effect
of grid spacing; they are not any model's output. The real season numbers on the slide come from
demo/data/season.js."""
from __future__ import annotations

import base64
import io
import os
from html import escape

import numpy as np
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'presentation', 'assets')
TXT = "'Red Hat Text','Helvetica Neue',Arial,sans-serif"
DSP = "'Red Hat Display','Helvetica Neue',Arial,sans-serif"
MONO = "'Red Hat Mono',ui-monospace,monospace"
RED, INK, MUTED, LINE, PINK = '#ee0000', '#151515', '#4d4d4d', '#d2d2d2', '#fae0e0'
AI, PHYS = '#5e40be', '#c46100'


def t(x, y, s, size=16, weight=400, fill=INK, anchor='start', font=TXT, extra=''):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" font-family="{font}" {extra}>{escape(s)}</text>'


def rect(x, y, w, h, fill='#fff', stroke=LINE, sw=1.5, rx=0, extra=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" rx="{rx}" {extra}/>'


def frame(title, sub, body, foot):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 1600 900" width="1600" height="900" font-family="{TXT}">'
            f'<title>{escape(title)}</title>'
            '<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#151515"/></marker>'
            '<marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#ee0000"/></marker></defs>'
            '<rect width="1600" height="900" fill="#fff"/><rect x="0" y="0" width="1600" height="8" fill="#ee0000"/>'
            + t(60, 78, title, 42, 700, font=DSP) + t(60, 114, sub, 20, 400, MUTED) + body
            + f'<line x1="60" y1="860" x2="1540" y2="860" stroke="{LINE}"/>' + t(60, 882, foot, 13, 400, '#8a8d90') + '</svg>')


# ---------------------------------------------------------------- the eyewall window
DOM = 240.0        # km across the panel
FINE = 0.5         # km, the "true" field
VMAX, RMW = 134.0, 15.0
STAGES = [  # dx km, name, models, colour
    (28.0, 'AI global grid · 0.25° ≈ 28 km', 'AIFS, GraphCast, AIGFS', AI),
    (13.0, 'Physics global · ≈ 13 km', 'GFS', PHYS),
    (9.0, 'Physics global · ≈ 9 km', 'ECMWF IFS', PHYS),
    (2.0, 'Hurricane nest · ≈ 2 km', 'HAFS-A, moving with the storm', PHYS),
]
WINDOW = 7  # effective resolution ≈ 7 grid lengths (Skamarock 2004)


def vortex():
    n = int(DOM / FINE)
    c = (np.arange(n) + 0.5) * FINE - DOM / 2
    x, y = np.meshgrid(c, c)
    r = np.hypot(x, y) + 1e-9
    v = np.where(r < RMW, VMAX * r / RMW, VMAX * (RMW / r) ** 0.5)
    u, w = -v * y / r, v * x / r          # cyclonic, counter-clockwise
    return u, w


def block(u, w, dx):
    """Vector-average the fine field over grid boxes of dx km (storm centred in a box), back to fine resolution."""
    n = u.shape[0]
    k = dx / FINE
    idx = np.floor((np.arange(n) - n / 2) / k + 0.5).astype(int)      # box index, 0 = the box at the centre
    idx -= idx.min()
    m = idx.max() + 1
    su = np.zeros((m, m)); sw = np.zeros((m, m)); cnt = np.zeros((m, m))
    I, J = np.meshgrid(idx, idx)
    np.add.at(su, (J, I), u); np.add.at(sw, (J, I), w); np.add.at(cnt, (J, I), 1)
    bu, bw = su / cnt, sw / cnt
    return np.hypot(bu[J, I], bw[J, I])


STOPS = [(0, (255, 255, 255)), (34, (226, 240, 250)), (50, (146, 197, 249)), (64, (255, 224, 114)), (83, (249, 154, 59)),
         (96, (238, 0, 0)), (113, (165, 0, 0)), (137, (94, 64, 190))]


def colour(v):
    xs = [s[0] for s in STOPS]
    out = np.zeros(v.shape + (3,))
    for ch in range(3):
        out[..., ch] = np.interp(v, xs, [s[1][ch] for s in STOPS])
    return out.astype(np.uint8)


def png(v, px):
    im = Image.fromarray(colour(v)).resize((px, px), Image.NEAREST)
    b = io.BytesIO(); im.save(b, 'PNG', optimize=True)
    return 'data:image/png;base64,' + base64.b64encode(b.getvalue()).decode()


def profile(v):
    n = v.shape[0]
    return v[n // 2, :]


def eyewall(animated: bool):
    u, w = vortex()
    true = np.hypot(u, w)
    fields = [block(u, w, dx) for dx, *_ in STAGES]
    peaks = [float(f.max()) for f in fields]
    N, P = len(STAGES), 3.0
    dur = N * P
    b = ''
    # panel A: the storm with the resolving window
    ax, ay, S = 60, 170, 470
    b += t(ax, 158, 'THE STORM (IDEALIZED)', 14, 700, MUTED)
    b += f'<image x="{ax}" y="{ay}" width="{S}" height="{S}" href="{png(true, S)}" preserveAspectRatio="none"/>' + rect(ax, ay, S, S, 'none', INK, 1)
    scale = S / DOM
    cx, cy = ax + S / 2, ay + S / 2
    b += f'<circle cx="{cx}" cy="{cy}" r="{RMW * scale:.1f}" fill="none" stroke="#151515" stroke-width="1.5" stroke-dasharray="4 4"/>'
    b += t(cx + RMW * scale + 6, cy - RMW * scale - 4, 'eyewall', 13, 700, INK)
    # the window, one per stage
    for i, (dx, name, models, col) in enumerate(STAGES):
        side = min(WINDOW * dx, DOM) * scale
        ib = f'<rect x="{cx - side / 2:.1f}" y="{cy - side / 2:.1f}" width="{side:.1f}" height="{side:.1f}" fill="none" stroke="{RED}" stroke-width="4"/>'
        lab = f'resolving window ≈ 7 × {dx:g} km = {WINDOW * dx:g} km'
        ib += rect(ax + 10, ay + S - 40, 330, 30, '#151515', '#151515', 0, 0, 'opacity="0.85"') + t(ax + 22, ay + S - 19, lab, 14, 700, '#fff')
        b += stage(i, N, P, ib, animated)
    b += t(ax, ay + S + 26, f'Peak {VMAX:.0f} kt at {RMW:.0f} km from the centre, like Simon at its peak.', 14, 400, MUTED)
    # panel B: what the grid sees
    bx = 570
    b += t(bx, 158, 'WHAT THE MODEL GRID SEES', 14, 700, MUTED)
    for i, (dx, name, models, col) in enumerate(STAGES):
        ib = f'<image x="{bx}" y="{ay}" width="{S}" height="{S}" href="{png(fields[i], S)}" preserveAspectRatio="none"/>'
        # grid lines (skip for 2 km: too dense to draw)
        if dx >= 9:
            k = dx * scale
            off = (S / 2 - k / 2) % k
            g = ''.join(f'<line x1="{bx + off + j * k:.1f}" y1="{ay}" x2="{bx + off + j * k:.1f}" y2="{ay + S}"/>' for j in range(int(S / k) + 1) if off + j * k <= S)
            g += ''.join(f'<line x1="{bx}" y1="{ay + off + j * k:.1f}" x2="{bx + S}" y2="{ay + off + j * k:.1f}"/>' for j in range(int(S / k) + 1) if off + j * k <= S)
            ib += f'<g stroke="#151515" stroke-opacity="0.35" stroke-width="1">{g}</g>'
        ib += rect(bx + 10, ay + 10, 360, 56, '#fff', col, 2, 0, 'opacity="0.95"') + t(bx + 22, ay + 34, name, 16, 700, col) + t(bx + 22, ay + 56, models, 14, 400, MUTED)
        ib += rect(bx + S - 190, ay + S - 70, 180, 60, '#151515', '#151515') + t(bx + S - 180, ay + S - 48, 'peak wind in the grid', 12, 400, '#c7c7c7') + t(bx + S - 180, ay + S - 20, f'{peaks[i]:.0f} kt of {VMAX:.0f}', 22, 700, '#fff', font=DSP)
        b += stage(i, N, P, ib, animated)
    b += rect(bx, ay, S, S, 'none', INK, 1)
    # panel C: the profile through the centre
    cxp, cyp, W, H = 1090, 190, 450, 300
    b += t(cxp, 158, 'WIND ACROSS THE STORM, KT', 14, 700, MUTED)
    b += rect(cxp, cyp, W, H, '#fff', LINE, 1)
    def px(km): return cxp + (km + DOM / 2) / DOM * W
    def py(kt): return cyp + H - kt / 140 * H
    for kt in (0, 50, 100):
        b += f'<line x1="{cxp}" y1="{py(kt):.1f}" x2="{cxp + W}" y2="{py(kt):.1f}" stroke="{LINE}"/>' + t(cxp - 6, py(kt) + 4, str(kt), 12, 400, MUTED, 'end')
    for km in (-100, 0, 100):
        b += t(px(km), cyp + H + 18, f'{km:+d} km' if km else '0', 12, 400, MUTED, 'middle')
    xs = (np.arange(true.shape[0]) + 0.5) * FINE - DOM / 2
    def path(vals):
        step = 2
        pts = ' '.join(f'{px(xs[j]):.1f},{py(vals[j]):.1f}' for j in range(0, len(xs), step))
        return pts
    b += f'<polyline points="{path(profile(true))}" fill="none" stroke="#151515" stroke-width="2.5"/>'
    b += t(cxp + W - 8, cyp + 18, 'the storm', 13, 700, INK, 'end')
    for i, (dx, name, models, col) in enumerate(STAGES):
        ib = f'<polyline points="{path(profile(fields[i]))}" fill="none" stroke="{col}" stroke-width="3.5"/>' + t(cxp + W - 8, cyp + 38, f'the {dx:g} km grid', 13, 700, col, 'end')
        b += stage(i, N, P, ib, animated)
    b += t(cxp, cyp + H + 50, 'A grid box averages everything inside it. When the box', 15, 400, INK)
    b += t(cxp, cyp + H + 72, 'is wider than the eyewall, the peak is averaged away:', 15, 400, INK)
    b += t(cxp, cyp + H + 94, 'right place, wrong strength.', 15, 700, RED)
    b += t(cxp, cyp + H + 132, 'In the real 2026 season, 48 h peak-wind bias:', 14, 700, INK)
    b += t(cxp, cyp + H + 154, 'AIFS −41 kt · AIGFS −30 · IFS −21 · GFS −19 · HAFS-A −5', 14, 400, MUTED)
    # bottom chips
    yb = 700
    for i, (dx, name, models, col) in enumerate(STAGES):
        x = 60 + i * 255
        b += rect(x, yb, 240, 136, '#fff', LINE, 1.5)
        if animated:
            b += f'<rect x="{x}" y="{yb}" width="240" height="136" fill="none" stroke="{RED}" stroke-width="4" opacity="0">{anim_on(i, N, P)}</rect>'
        elif i == 0:
            b += rect(x, yb, 240, 136, 'none', RED, 4)
        b += f'<image x="{x + 12}" y="{yb + 12}" width="80" height="80" href="{png(fields[i], 80)}" preserveAspectRatio="none"/>'
        b += t(x + 104, yb + 36, f'{dx:g} km', 24, 700, col, font=DSP) + t(x + 104, yb + 58, (', '.join(models.split(', ')[:2]) if dx > 20 else models.split(',')[0]), 13, 400, MUTED)
        b += t(x + 104, yb + 86, f'{peaks[i]:.0f} kt seen', 15, 700, INK)
        b += t(x + 12, yb + 120, 'eyewall resolved' if WINDOW * dx <= 2 * RMW else 'eyewall averaged away', 13, 700, '#3d7317' if WINDOW * dx <= 2 * RMW else RED)
    b += rect(1090, yb, 450, 136, '#151515', '#151515')
    b += t(1110, yb + 38, 'Right tool, right time', 20, 700, '#fff', font=DSP)
    b += t(1110, yb + 68, 'AI grid for where the storm goes (days, 1,000s km).', 14, 400, '#e0e0e0')
    b += t(1110, yb + 92, 'A 2 km physics nest for how strong it gets.', 14, 400, '#e0e0e0')
    b += t(1110, yb + 116, 'Hybrid, not replacement.', 14, 700, '#ff8a8a')
    if animated:
        b += t(ax + S + 40, ay + S + 26, f'Animated: the grid steps 28 → 13 → 9 → 2 km, {P:g} s each.', 14, 400, MUTED)
    return frame('The grid window: why AI sees where, but not how strong',
                 'A model resolves only features several grid boxes wide. Shrink the box from 28 km to 2 km and the eyewall appears.', b,
                 'Idealized modified Rankine vortex (134 kt at 15 km radius), vector-averaged per grid box: an illustration, not model output. Window ≈ 7Δx: Skamarock (2004), MWR. Bias: weather-ai season.js, 2026 EPAC.')


def stage(i, n, p, inner, animated):
    """Group shown during stage i of n (p seconds each, looping); the still version shows stage 0 only."""
    if not animated:
        return f'<g>{inner}</g>' if i == 0 else ''
    return f'<g opacity="{1 if i == 0 else 0}">{anim_on(i, n, p)}{inner}</g>'


def anim_on(i, n, p):
    if i == 0:
        kt, vals = [0, 1 / n, 1], ['1', '0', '0']
    else:
        kt, vals = [0, i / n, (i + 1) / n, 1], ['0', '1', '0', '0']
    return f'<animate attributeName="opacity" dur="{n * p:g}s" repeatCount="indefinite" calcMode="discrete" keyTimes="{";".join(f"{k:.4f}" for k in kt)}" values="{";".join(vals)}"/>'


# ---------------------------------------------------------------- the zoom-out
def zoomout(animated: bool):
    b = ''
    # three tiers
    cols = [
        (60, 'EDGE', 'where the decision is made', [
            ('Laptop', ['RHEL or Podman Desktop', 'Replay + small chat model', 'RamaLama, fully offline']),
            ('Port, ship, clinic, site', ['MicroShift: 2 cores, 2 GB', 'Last forecast and alerts cached', 'Works when the link fails']),
        ]),
        (1190, 'CLOUD', 'where the data and the burst live', [
            ('Open data in', ['NOAA open data on AWS', 'ECMWF open data, CC BY 4.0', 'Open AIFS weights']),
            ('OpenShift in the cloud', ['ROSA · ARO · OpenShift Dedicated', 'ROSA GovCloud: FedRAMP High', 'GPU burst for ensembles']),
        ]),
    ]
    for x, head, sub, boxes in cols:
        b += rect(x, 150, 350, 560, '#f2f2f2', '#f2f2f2', 0, 0)
        b += t(x + 20, 186, head, 22, 700, RED, font=DSP) + t(x + 20, 210, sub, 14, 400, MUTED)
        for j, (h, ls) in enumerate(boxes):
            y = 236 + j * 230
            b += rect(x + 20, y, 310, 200, '#fff', LINE)
            b += t(x + 36, y + 36, h, 20, 700, font=DSP)
            b += ''.join(t(x + 36, y + 76 + k * 30, '• ' + l, 15, 400) for k, l in enumerate(ls))
    # data centre in the middle, holding the two halves
    x0 = 500
    b += rect(x0, 150, 600, 560, '#fff', INK, 2)
    b += t(x0 + 20, 186, 'DATA CENTRE', 22, 700, RED, font=DSP) + t(x0 + 20, 210, 'inside the agency’s walls, every cycle, many users', 14, 400, MUTED)
    b += rect(x0 + 20, 228, 560, 40, '#151515', '#151515') + t(x0 + 300, 254, 'Red Hat OpenShift AI on OpenShift', 17, 700, '#fff', 'middle')
    # the two halves (zoom target)
    hy = 290
    b += rect(x0 + 20, hy, 270, 250, '#fff', AI, 3)
    b += t(x0 + 36, hy + 30, 'HALF 1 · FORECAST AI', 14, 700, AI) + t(x0 + 36, hy + 58, 'Predictive: a number', 19, 700, font=DSP)
    b += ''.join(t(x0 + 36, hy + 92 + k * 26, l, 15, 400) for k, l in enumerate(['AIFS, GraphCast, AIGFS', 'beside physics guidance', 'Served by KServe', 'Scored every storm']))
    b += rect(x0 + 310, hy, 270, 250, '#fff', PHYS, 3)
    b += t(x0 + 326, hy + 30, 'HALF 1 · CHAT ASSISTANT', 14, 700, PHYS) + t(x0 + 326, hy + 58, 'Generative: language', 19, 700, font=DSP)
    b += ''.join(t(x0 + 326, hy + 92 + k * 26, l, 15, 400) for k, l in enumerate(['Small model + tools', 'vLLM behind the MaaS', 'gateway: quotas, showback', 'Every number from a tool']))
    b += f'<line x1="{x0 + 440}" y1="{hy + 215}" x2="{x0 + 295}" y2="{hy + 215}" stroke="#151515" stroke-width="2.5" marker-end="url(#ar)"/>' + t(x0 + 370, hy + 238, 'tool call', 13, 700, INK, 'middle')
    b += rect(x0 + 20, 560, 560, 130, '#f2f2f2', '#f2f2f2')
    b += t(x0 + 40, 592, 'HALF 2 · SYSTEMS AND SOLUTIONS', 14, 700, RED)
    b += t(x0 + 40, 622, 'Open data mirrored in (oc-mirror for disconnected sites),', 16, 400)
    b += t(x0 + 40, 648, 'the same container image from laptop to cluster,', 16, 400)
    b += t(x0 + 40, 674, 'forecasts and alerts pushed out to the edge.', 16, 400)
    # flows
    b += f'<line x1="1186" y1="350" x2="1106" y2="350" stroke="{RED}" stroke-width="3" marker-end="url(#arr)"/>'
    b += f'<line x1="496" y1="400" x2="416" y2="400" stroke="{RED}" stroke-width="3" marker-end="url(#arr)"/>'
    b += f'<line x1="414" y1="600" x2="494" y2="600" stroke="#151515" stroke-width="2" marker-end="url(#ar)"/>'
    b += t(1145, 338, 'data in', 13, 700, RED, 'middle') + t(455, 388, 'forecast out', 13, 700, RED, 'middle') + t(455, 588, 'site status', 13, 700, INK, 'middle')
    # platform bar
    b += rect(60, 726, 1480, 110, '#151515', '#151515')
    b += t(90, 764, 'One platform under both halves, at every footprint', 22, 700, '#fff', font=DSP)
    items = ['RHEL', 'OpenShift', 'OpenShift AI', 'MicroShift', 'Ansible Automation Platform', 'Advanced Cluster Management']
    xx = 90
    for it in items:
        w = 12 + len(it) * 9.6
        b += rect(xx, 784, w, 34, '#292929', '#4d4d4d', 1, 17) + t(xx + w / 2, 806, it, 15, 700, '#fff', 'middle')
        xx += w + 12
    body = b
    if animated:
        # start zoomed on the two halves, zoom out, hold, loop
        fx, fy, k = x0 + 300, hy + 125, 2.35
        tx, ty = 800 - fx * k, 490 - fy * k
        common = 'dur="14s" repeatCount="indefinite" calcMode="spline" keyTimes="0;0.18;0.42;1" keySplines="0 0 1 1;0.45 0 0.2 1;0 0 1 1"'
        body = (f'<g transform="translate({tx:.1f},{ty:.1f})"><animateTransform attributeName="transform" type="translate" {common} '
                f'values="{tx:.1f},{ty:.1f};{tx:.1f},{ty:.1f};0,0;0,0"/>'
                f'<g transform="scale({k})"><animateTransform attributeName="transform" type="scale" {common} values="{k};{k};1;1"/>' + b + '</g></g>')
        body = f'<clipPath id="clipz"><rect x="0" y="130" width="1600" height="716"/></clipPath><g clip-path="url(#clipz)">{body}</g>'
    return frame('Zoom out: one platform from the edge to the cloud',
                 'The two kinds of AI are one workload pair. Red Hat carries them wherever the data lands and the decision is made.', body,
                 'ROSA GovCloud FedRAMP High and the MaaS gateway: Red Hat docs cited in the Two kinds of AI talk. MicroShift minimum: Red Hat docs. Use cases are discovery ideas.')


def main():
    os.makedirs(OUT, exist_ok=True)
    for name, svg in (('hero-eyewall.svg', eyewall(True)), ('hero-eyewall-still.svg', eyewall(False)),
                      ('hero-zoomout.svg', zoomout(True)), ('hero-zoomout-still.svg', zoomout(False))):
        with open(os.path.join(OUT, name), 'w', encoding='utf-8') as f:
            f.write(svg)
        print('wrote', os.path.join('presentation', 'assets', name), f'{len(svg) // 1024} KB')


if __name__ == '__main__':
    main()
