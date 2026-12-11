import re, sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src).read()
def emb(m):
    blk = m.group(0)
    img = re.search(r'data-pptx-img="([^"]+)"', blk)
    return blk
parts = s.split('\n---\n')
for i, part in enumerate(parts):
    im = re.search(r'data-pptx-img="([^"]+)"', part)
    if im:
        part = re.sub(r'<iframe[^>]*></iframe>', f'![w:1160 center]({im.group(1)})', part)
        part = part.replace('runs inside the slide · click into it to use it · the pill opens it full screen', 'screenshot of the live demo · click the red button to open it live')
    part = re.sub(r'<video[^>]*></video>\n?', '', part)
    part = re.sub(r'\]\((\.\./assets/)hero-(eyewall|zoomout|steering)\.svg\)', r'](\1hero-\2-still.svg)', part)
    parts[i] = part
open(dst, 'w').write('\n---\n'.join(parts))
