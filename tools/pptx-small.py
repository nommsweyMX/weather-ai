#!/usr/bin/env python3
"""Make a small copy of a marp-made .pptx for Google Slides: each slide picture re-saved as JPEG,
presenter notes and live-demo buttons kept, embedded videos left out (Google Slides cannot play them;
the video slides keep their poster picture and get a link to the video on Pages).

    python3 tools/pptx-small.py right-tool-20.pptx right-tool-20-google.pptx [width] [quality]
"""
import io
import sys

from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_SHAPE_TYPE
from pptx.util import Pt

VIDEO_URL = {
    'laptop': 'https://nommsweymx.github.io/weather-ai/presentation/assets/laptop-session.mp4',
    'walkthrough': 'https://nommsweymx.github.io/weather-ai/presentation/media/ai-weather-demo-walkthrough.mp4',
}

src, out = sys.argv[1:3]
width = int(sys.argv[3]) if len(sys.argv) > 3 else 1600
quality = int(sys.argv[4]) if len(sys.argv) > 4 else 78
a = Presentation(src)
b = Presentation()
b.slide_width, b.slide_height = a.slide_width, a.slide_height
W, H = a.slide_width, a.slide_height
blank = b.slide_layouts[6]


def jpeg(blob):
    im = Image.open(io.BytesIO(blob)).convert('RGB')
    if im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, 'JPEG', quality=quality, optimize=True)
    buf.seek(0)
    return buf


def button(slide, x, y, w, h, text, url):
    shp = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h)
    shp.fill.solid(); shp.fill.fore_color.rgb = RGBColor(0xEE, 0, 0); shp.line.fill.background()
    shp.text_frame.text = text
    r = shp.text_frame.paragraphs[0].runs[0]
    r.font.size = Pt(14); r.font.bold = True; r.font.color.rgb = RGBColor(255, 255, 255)
    shp.click_action.hyperlink.address = url


videos = 0
for s in a.slides:
    n = b.slides.add_slide(blank)
    has_movie = False
    for rid in s._element.xpath('./p:cSld/p:bg//a:blip/@r:embed'):
        n.shapes.add_picture(jpeg(s.part.related_part(rid).blob), 0, 0, W, H)
    for shp in s.shapes:
        if shp.shape_type == MSO_SHAPE_TYPE.MEDIA:
            if shp.width < W:  # full-slide animation videos are added in Google Slides from Drive instead
                has_movie = True
            continue
        if shp.shape_type == MSO_SHAPE_TYPE.PICTURE:
            n.shapes.add_picture(jpeg(shp.image.blob), shp.left, shp.top, shp.width, shp.height)
        elif shp.click_action.hyperlink.address:
            button(n, shp.left, shp.top, shp.width, shp.height, shp.text_frame.text, shp.click_action.hyperlink.address)
    notes = s.notes_slide.notes_text_frame.text if s.has_notes_slide else ''
    if has_movie:
        videos += 1
        key = 'laptop' if 'laptop' in notes.lower() and 'walkthrough' not in notes.lower()[:200] else 'walkthrough'
        button(n, int(W * 0.775), int(H * 0.80), int(W * 0.2), int(H * 0.06), 'Play the video ↗', VIDEO_URL[key])
    if notes:
        n.notes_slide.notes_text_frame.text = notes
b.save(out)
print('slides', len(b.slides), 'video slides linked', videos)
