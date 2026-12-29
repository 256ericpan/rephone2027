"""Rear and right profiles for the A1 volume study. Dimensions are in mm."""
from html import escape

TEAL = '#153f43'
MID = '#568081'
LIME = '#c1e349'
IVORY = '#f8faf4'


def rect(x, y, w, h, r, fill, edge=TEAL, stroke=.42):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" '
            f'fill="{fill}" stroke="{edge}" stroke-width="{stroke}"/>')


def dot(x, y, r, fill, edge=TEAL, stroke=.35):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" '
            f'stroke="{edge}" stroke-width="{stroke}"/>')


def txt(x, y, text, size, color=TEAL, bold=False):
    return (f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="middle" '
            f'font-weight="{700 if bold else 400}" fill="{color}">{escape(text)}</text>')


def lens(x, y, r):
    return (dot(x, y, r, '#d2dad8') + dot(x, y, r*.82, TEAL) +
            dot(x, y, r*.64, '#618184') + dot(x, y, r*.44, '#102c31') +
            dot(x-r*.21, y-r*.21, r*.12, IVORY, 'none'))


def face(p):
    w, h, depth = p['size_mm']
    cx, cy = w/2, h/2
    key = p['id']
    # Orthographic outlines share the same scale. No connector pin geometry.
    block = rect(w + 5, 0, depth, h, 2, '#d2dcd9') + rect(w + 6, 2, 1.4, h-4, .6, MID, 'none')
    block += rect(w+depth+2.3, 6, 1.3, 7, .5, LIME, 'none')
    block += rect(0, 0, w, h, 4, '#e6eee9') + rect(1.4, 1.4, w-2.8, h-2.8, 3.1, 'none', MID, .22)
    if key == 'ARRAY':
        block += dot(cx, cy, 18.25, 'none', MID, .28)
        for x in (cx-22, cx+22):
            for y in (cy-22, cy+22):
                block += dot(x,y,3.25,TEAL) + dot(x,y,2.15,LIME) + dot(x,y,.92,TEAL)
        block += dot(cx,cy,13.4,TEAL)
        for x, n in zip(range(-4,5),[2,5,10,6,15,9,5,8,3]):
            block += rect(cx+2*x-.44,cy-n/2,.88,n,.44,LIME,'none')
        block += rect(cx-4,h-7,8,1.6,.75,LIME)
    elif key == 'CLIMATE':
        block += rect(3,3,w-6,26,3,TEAL)
        for y in range(6,27,4):
            block += rect(6,y,w-12,1.35,.6, '#a7bdb7', 'none')
        block += rect(13,34,12,12,6,LIME) + dot(19,40,2.2,TEAL)
    elif key == 'WATCH':
        block += lens(cx,20,14.4) + rect(6,40,w-12,7,2,TEAL)
        block += rect(9,42.6,9,1.8,.8,LIME,'none') + dot(w-10,43.5,1,IVORY)
    elif key == 'THERMAL':
        block += rect(5,5,w-10,29,4,TEAL) + rect(8,8,w-16,23,2,'#536d6d')
        block += lens(cx,19.5,8.3)
        for i in range(7):
            block += rect(6+i*4.7,40,3.5,4,.5, LIME if i < 3 else MID,'none')
    elif key == 'MESH':
        block += rect(2.5,2.5,w-5,25,3,'#cfeb70')
        for y in [7,13,19]:
            block += rect(8,y,w-16,2,.65,TEAL,'none')
        for x,y in [(8,8),(32,14)]:
            block += rect(x,y,2,6,.7,TEAL,'none')
        block += rect(6,35,w-12,24,2,TEAL)
        for i in range(5):
            block += rect(11+i*4.4,53-i*3,2.4,2+i*3,.7,LIME,'none')
    elif key in ('STATION','TRACE'):
        block += rect(4,5,w-8,33,3,TEAL)
        if key=='STATION':
            for i in range(3):
                y=13+i*7
                block += f'<path d="M9 {y}h21q5 0 3-3" stroke="{LIME}" stroke-width="1.4" fill="none"/>'
        else:
            for y in [15,26]:
                block += f'<path d="M8 {y}h6v-5h6v10h7v-5h10" stroke="{LIME}" stroke-width="1.3" fill="none"/>'
        block += rect(7,43,32,16,2,'#9fb6b3') + rect(10,46,26,12,2,TEAL)
        block += rect(13 if key=='STATION' else 27,47,6,2,.4,LIME,'none')
    elif key == 'COMPUTE':
        block += lens(15,15,10) + rect(29,6,16,18,2,TEAL)
        for i in range(3):
            block += dot(33+4*i,15,1.1,LIME)
        for x in range(6,47,4):
            block += rect(x,31,2,28,1,MID,'none')
    else:
        raise ValueError(key)
    return f'<g transform="translate({-(w+depth+5)/2} {-h/2})">{block}</g>'


def svg(packs):
    cols = min(4,len(packs))
    cell_w, cell_h = 112, 106
    w, h = cols*cell_w, ((len(packs)+cols-1)//cols)*cell_h
    body = []
    for i,p in enumerate(packs):
        dims = ' × '.join(map(str,p['size_mm'])) + ' mm'
        x, y = (i%cols+.5)*cell_w, (i//cols)*cell_h
        body.append(f'<g transform="translate({x} {y+41})">')
        body.append(face(p))
        body.append(txt(0,44,p['id'],6.2,TEAL,True))
        body.append(txt(0,53,dims,4.35,'#466867'))
        body.append('</g>')
    title = ' / '.join(p['id'] for p in packs)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
            f'width="{w*3}" height="{h*3}" font-family="DejaVu Sans, sans-serif">\n'
            f'<title>{title} · A1 · Proposed outer dimensions</title>\n'
            + rect(0,0,w,h,5,IVORY,'none') + '\n' + '\n'.join(body) + '\n</svg>\n')
