"""Add clickable demo buttons and embedded videos to a marp-made .pptx, driven by data-pptx-* markers in the deck source."""
import re, sys, os
from pptx import Presentation
from pptx.util import Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.util import Pt
deck, pptx_in, pptx_out = sys.argv[1:4]
base = os.path.dirname(os.path.abspath(deck))
parts = open(deck).read().split('\n---\n')[1:]
prs = Presentation(pptx_in)
W, H = prs.slide_width, prs.slide_height
assert len(prs.slides) == len(parts), (len(prs.slides), len(parts))
def button(slide, url, label):
    w, h = int(W * 0.2), int(H * 0.06)
    shp = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, W - w - int(W * 0.025), int(H * 0.88), w, h)
    shp.fill.solid(); shp.fill.fore_color.rgb = RGBColor(0xEE, 0, 0); shp.line.fill.background()
    tf = shp.text_frame; tf.text = f'Open live: {label} ↗'
    r = tf.paragraphs[0].runs[0]; r.font.size = Pt(14); r.font.bold = True; r.font.color.rgb = RGBColor(255, 255, 255)
    shp.click_action.hyperlink.address = url
n_links = n_vid = 0
for i, part in enumerate(parts):
    slide = prs.slides[i]
    for m in re.finditer(r'data-pptx-link="([^"]+)" data-pptx-label="([^"]+)"', part):
        button(slide, m.group(1), m.group(2)); n_links += 1
    if 'data-pptx-link' not in part:
        m = re.search(r'class="launch">(.*?)</div>', part)
        if m:
            a = re.search(r'href="([^"]+)"[^>]*>([^<]+?) ↗</a>', m.group(1))
            if a:
                button(slide, a.group(1), a.group(2)); n_links += 1
    v = re.search(r'data-pptx-video="([^"]+)" data-pptx-poster="([^"]+)" data-pptx-box="(\w+)"', part)
    if v:
        mp4, poster, box = (os.path.join(base, v.group(1)), os.path.join(base, v.group(2)), v.group(3))
        if box == 'full':
            x, y, w = 0, 0, W
        elif box == 'right':
            x, y, w = W // 2, int(H * 0.12), W // 2 - int(W * 0.01)
        else:
            w = int(W * 0.64); x, y = (W - w) // 2, int(H * 0.17)
        h = H if box == 'full' else int(w * 9 / 16)
        slide.shapes.add_movie(mp4, x, y, w, h, poster_frame_image=poster, mime_type='video/mp4'); n_vid += 1
prs.save(pptx_out)
print('links', n_links, 'videos', n_vid)
