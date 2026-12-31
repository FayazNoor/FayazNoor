# Stats A, the poster: the number is written in the names of the projects, languages and tools are as big as their use.
from art import *
import random
def block(a, text, x, y, w, h, fill='ink', grow=125, middle=False):       # one word that fills a box: the letters become wide or narrow
    best = None
    for wd in range(62, grow + 1, 3):
        f = black(wd); z = min(w / f.width(text, 1), h / .7); u = f.width(text, z)
        if best is None or z * u > best[0]: best = (z * u, f, z)
    _, f, z = best; a.t(text, z, x - z * .035, y + h - (h - z * .7) / 2 * middle, f, fill); return f.width(text, z), z
def draw(c, theme, phone):
    a = Art(400 if phone else 846, theme); W = a.w; rnd = random.Random(5)
    # 1: the number, made of the names of the projects, mixed; the more I helped, the more often it comes
    z = 224 if phone else 262; f = black(100); s = str(c['pulls'])
    while f.width(s, z) > (W + 6 if phone else 520): z -= 2
    nw, nh = f.width(s, z), z * .7 + 3; a.defs.append(f'<clipPath id="n"><path d="{f.path(s, z, x=-z * .04, y=nh + 2)}"/></clipPath>'); a.raw('<g clip-path="url(#n)">'); a.r(0, 0, nw, nh + 8, 'ink')
    names = [p for p, _ in c['titles']]; rnd.shuffle(names); k = 0; m = 8.6; y = 9; ids = {}
    while y < nh + 10:
        x = -rnd.random() * 40
        while x < nw:
            p = names[k % len(names)]; k += 1; wd = FONTS['monob'].width(p, m)
            if p not in ids: ids[p] = f'p{len(ids)}'; a.defs.append(f'<path id="{ids[p]}" d="{FONTS["monob"].path(p, m, p=2)}"/>')
            if rnd.random() < .07 and 0 < x < nw - wd: a.light(f'<rect x="{num(x - 3)}" y="{num(y - 8.6)}" width="{num(wd + 6)}" height="11.4" fill="{PURPLE}"/><use href="#{ids[p]}" x="{num(x)}" y="{num(y)}" fill="#fff"/>')
            a.raw(f'<use href="#{ids[p]}" x="{num(x)}" y="{num(y)}" fill="{a.c["worn"]}"/>'); x += wd + 6
        y += 11.4
    # the lights belong over the grey names
    i = a.out.index('<g clip-path="url(#n)">'); part = a.out[i:]; a.out[i:] = [p for p in part if 'class="l"' not in p] + [p for p in part if 'class="l"' in p] + ['</g>']
    x, y = (0, nh + 38) if phone else (nw + 26, 0)
    lines = [('accepted pull requests', 'bold', 27, 'ink'), (f'in {c["projects"]} open-source projects.', 'bold', 27, 'ink'), ('The number is written in their', 'body', 17, 'soft'), ('names. The lights visit them.', 'body', 17, 'soft')]
    yy = y + (0 if phone else 21)
    k = min(1, (W - x) / max(FONTS[fo].width(t, zz) for t, fo, zz, _ in lines))
    for t, fo, zz, col in lines: a.t(t, zz * k, x, yy, fo, col); yy += 33 if fo == 'bold' else 24
    if not phone: a.t(f'{c["own"]} {"" if c["private"] else "public "}projects of my own, {len(c["languages"])} languages', 14, x, nh - 2, 'body', 'soft')
    y = (yy if phone else nh) + (24 if phone else 44)
    def head(t, note):
        nonlocal y; a.t(t, 19, 0, y + 14, 'bold'); a.t(note, 13.5, *((0, y + 34) if phone else (W, y + 14)), 'body', 'soft', 'start' if phone else 'end'); y += 50 if phone else 30
    # 2: languages
    L = c['languages']; n = [p + o for _, p, o in L]; head('Languages', 'pull requests and own projects that use each one'); g = 6
    def box(i, x, y, w, h, fill, ink):
        a.r(x, y, w, h, fill); pad = 14 if h > 60 else 9; note = 24 if h > 60 else 0; block(a, L[i][0], x + pad, y + pad, w - 2 * pad - (0 if note else 34), h - 2 * pad - note - (10 if note and L[i][0] in ('Python', 'TypeScript', 'JavaScript') else 0), ink, middle=not note)
        a.t(str(n[i]), 17 if note else 14, *((x + pad, y + h - 11) if note else (x + w - 9, y + h / 2 + 5)), 'monob', ink, 'start' if note else 'end')
    if phone:
        box(0, 0, y, W, 128, PURPLE, '#ffffff'); y += 128 + g; w = (W - g) * .6; box(1, 0, y, w, 96, 'ink', 'on'); box(2, w + g, y, W - w - g, 96, 'line', 'ink'); y += 96 + g; rest, cols = range(3, min(len(L), 11)), 2
    else:
        H = 176; tot = sum(n[:4]); w3 = max(176, (W - 2 * g) * (n[2] + n[3]) / tot); w1 = (W - 2 * g - w3) * n[0] / (n[0] + n[1]); w2 = W - 2 * g - w3 - w1; h3 = max(.52, min(.66, n[2] / (n[2] + n[3]))) * (H - g)
        box(0, 0, y, w1, H, PURPLE, '#ffffff'); box(1, w1 + g, y, w2, H, 'ink', 'on'); box(2, W - w3, y, w3, h3, 'line', 'ink'); box(3, W - w3, y + h3 + g, w3, H - g - h3, 'line', 'ink'); y += H + g; rest = range(4, min(len(L), 10)); cols = len(rest)
    for j, i in enumerate(rest): w = (W - g * (cols - 1)) / cols; box(i, j % cols * (w + g), y + j // cols * (40 + g), w, 40, 'panel', 'ink')
    y += -(-len(rest) // cols) * (40 + g) + 34
    # 3: tools
    head('Tools', 'from the code of my own projects, the most used ones first'); G = list(c['tools'].items()); cols = 2 if phone else 4; gap = 26 if phone else 30; cw = (W - gap * (cols - 1)) / cols
    for r in range(0, len(G), cols):
        H = 236 if phone else 250
        for i, (name, T) in enumerate(G[r:r + cols]):
            x = i * (cw + gap); T = T[:9]; a.t(name, 13.5, x, y + 11, 'body', 'soft'); wt = [1 + .4 * (m - 1) for _, m in T]; low = lambda t: any(q in t for q in 'gpyQj'); free = H - 26; words = []
            for t, m in T:                                  # first every word at its size, then what is left goes between them
                keep, a.out = a.out, []; h = min(46, (free - 9 * len(T)) * (1 + .4 * (m - 1)) / sum(wt)); u, z = block(a, t, x, 0, cw, h); words.append((a.out[0], u, z, h, low(t))); a.out = keep
            used = sum(z * (.7 + .17 * l) for _, _, z, _, l in words); gy = min(20, max(6, (free - used) / max(1, len(words) - 1))); yy = y + 26
            for p, u, z, h, l in words:
                p = p.replace('<path ', f'<path transform="translate(0 {num(yy - h + z * .7)})" '); a.raw(p); a.light(f'<rect x="{num(x - 5)}" y="{num(yy - 5)}" width="{num(u + 9)}" height="{num(z * (.7 + .17 * l) + 9)}" fill="{PURPLE}"/>' + re.sub(r'fill="[^"]*"', 'fill="#fff"', p)); yy += z * (.7 + .17 * l) + gy
        y += H + 38
    # 4: newest
    head('Latest accepted', when(c)); y = latest(a, c, y + 2, phone)
    return a.svg(y + 4, 'Stats: accepted pull requests, languages and tools of Fayaz Noor')
if __name__ == '__main__': main('poster', draw)
