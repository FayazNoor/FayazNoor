# A wall made of nothing but the real titles of my accepted pull requests, each one exactly once (the newest 300, when there are more). Where the letters are heavy, my name appears.
# One title after the other lights up in purple, the colour GitHub gives to a pull request that was accepted.
# python titles_page.py counts.json <folder>
import sys, io, re, base64, json, pathlib, random, numpy as np
from concurrent.futures import ProcessPoolExecutor
from PIL import Image, ImageDraw, ImageFont
from letters import Font, num
F = str(pathlib.Path(__file__).resolve().parent / 'fonts'); OUT = pathlib.Path(sys.argv[2]); W, H = 1692, 836; SS = 2
ALL = json.loads(pathlib.Path(sys.argv[1]).read_text())['titles']; pulls = ALL[-300:]; assert len(pulls) > 100, 'too few titles for a wall'
clean = lambda t: re.sub(r'\s+', ' ', re.sub(r'[^\x20-\x7e]', '', t.replace('`', '').replace('\u2019', "'").replace('\u2026', '...'))).strip()
stream = []                                                                     # one long line: (letter, number of the title, is it the name of the project)
for i, p in enumerate(pulls): stream += [(c, i, 1) for c in p[0]] + [(' ', i, 0)] + [(c, i, 0) for c in clean(p[1])] + [(' ', -1, 0)] * 2
stream = stream[:-2]; n = len(stream)
def cells(c, r): cw, ch = W / c, H / r; return [(x, y) for y in range(r) for x in range(c)]
best = min(((lambda k: (k - n if k >= n else 1e6) + abs((W / c) / (H / r) - .60) * 5000)(len(cells(c, r))), c, r) for c in range(180, 270) for r in range(60, 100)); NC, NR = best[1:]; CELL = cells(NC, NR); CW, CH = W / NC, H / NR
def shape():                                                                    # his name as one smooth shape: inside it the wall is dark with light letters
    f = lambda z: (lambda q: (q.set_variation_by_axes([900, 100]), q)[1])(ImageFont.truetype(F + '/Archivo.ttf', z)); z = 1000 * (W - 60) / f(1000).getlength('Fayaz'); im = Image.new('L', (W * SS, H * SS), 0); d = ImageDraw.Draw(im); g = f(round(z * SS)); base = 22 + .69 * z
    for t, y in (('Fayaz', base), ('Noor', base + .752 * z)): d.text((26 * SS, y * SS), t, font=g, fill=255, anchor='ls')
    x0, t, x1, b = im.getbbox(); up = round((H * SS - t - b) / 2); mid = Image.new('L', im.size, 0); mid.paste(im, (0, up)); return mid, z, base + .752 * z + up / SS      # in the middle from top to bottom
NAME, SIZE, BASE2 = shape()
def mono(w, size): f = ImageFont.truetype(F + '/MartianMono.ttf', size); f.set_variation_by_axes([w if 'eight' in str(a['name']) else 75 for a in f.get_variation_axes()]); return f
def wall(theme):
    dark = theme == 'dark'; size = 40 * CW * SS / mono(400, 40).getlength('n') * .985; f = {0: mono(330, round(size, 1)), 1: mono(640, round(size, 1))}
    def sheet(ground, title, project):
        im = Image.new('RGB', (W * SS, H * SS), ground); d = ImageDraw.Draw(im)
        for (c, _, p), (x, y) in zip(stream, CELL):
            if c != ' ': d.text(((x + .5) * CW * SS, (y + .5) * CH * SS), c, font=f[p], fill=project if p else title, anchor='mm')
        return im
    out, inn = (sheet('#0d1117', '#36404c', '#4d5a69'), sheet('#f0f6fc', '#5b6572', '#0d1117')) if dark else (sheet('#ffffff', '#c3cad2', '#a3adb8'), sheet('#14171b', '#aab4bf', '#ffffff'))
    out.paste(inn, (0, 0), NAME); im = out.resize((W, H), Image.LANCZOS); b = io.BytesIO(); im.save(b, 'WEBP', quality=62, method=6); return 'data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode()
# the titles that light up: as shapes, laid exactly over the wall
T = 24.; SHOWN = 34; LIFE = 2.9
def lights():
    rnd = random.Random(11); at = {}
    for (c, i, p), xy in zip(stream, CELL): at.setdefault(i, []).append((c, *xy))
    del at[-1]; good = [i for i, q in at.items() if 34 <= len(q) <= 92]; rnd.shuffle(good); pick = []
    for i in good:                                                              # spread over the wall: neighbours in time are far apart
        y = at[i][0][2]; x = at[i][0][1]
        if all(abs(y - at[j][0][2]) > 9 or abs(x - at[j][0][1]) > 90 for j in pick[-5:]) and all(abs(y - at[j][0][2]) > 1 for j in pick): pick.append(i)
        if len(pick) == SHOWN: break
    f = Font('MartianMono', wght=760, wdth=75); size = CW / f.width('n', 1) * .985; glyph, out = {}, []
    for k, i in enumerate(pick):
        runs = {}
        for c, x, y in at[i]: runs.setdefault(y, []).append(x)
        g = ''.join(f'<rect x="{num(min(v) * CW - 5)}" y="{num(y * CH - .6)}" width="{num((max(v) - min(v) + 1) * CW + 10 - (CW if len(runs) == 1 else 0))}" height="{num(CH + 1.2)}" rx="3" fill="#8250df"/>' for y, v in runs.items()) + ''.join(f'<use href="#g{ord(c)}" x="{num((x + .5) * CW)}" y="{num((y + .5) * CH + size * .33)}"/>' for c, x, y in at[i] if c != ' ' and not glyph.setdefault(c, 0)); out.append((k, g))
    defs = ''.join(f'<path id="g{ord(c)}" d="{f.path(c, size, 0, 0, anchor="middle", p=2)}"/>' for c in glyph); return defs, out
if __name__ == '__main__':
    print(n, 'letters in', len(CELL), 'places, grid', NC, 'x', NR, 'cell', round(CW, 2), round(CH, 2), 'name', round(SIZE), 'base', round(BASE2)); defs, li = lights()
    with ProcessPoolExecutor(2) as ex: walls = dict(zip(('light', 'dark'), ex.map(wall, ('light', 'dark'))))
    for theme, ink, soft, hot, halo in (('light', '#1f2328', '#59636e', '#8250df', '#ffffff'), ('dark', '#f0f6fc', '#9198a1', '#c297ff', '#0d1117')):
        css = f'@keyframes l{{0%{{opacity:0}}{num(100 * .35 / T, 2)}%,{num(100 * (LIFE - .7) / T, 2)}%{{opacity:1}}{num(100 * LIFE / T, 2)}%,100%{{opacity:0}}}}.l{{opacity:0;animation:l {num(T)}s linear infinite}}'
        body = ''.join(f'<g class="l" style="animation-delay:{num(k * T / SHOWN - 1.2 - (T if k * T / SHOWN < 1.2 else 0), 2)}s">{g}</g>' for k, g in li)
        svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W // 2}" height="{H // 2}" role="img" aria-label="Fayaz Noor, Full-Stack AI Engineer. The name is written in the titles of his accepted pull requests."><style>{css}@media (prefers-reduced-motion:reduce){{.l{{animation:none}}}}</style><defs>{defs}</defs><image href="{walls[theme]}" width="{W}" height="{H}"/><g fill="#ffffff">{body}</g></svg>'''
        OUT.mkdir(parents=True, exist_ok=True); (OUT / f'titles-{theme}.svg').write_text(svg); print(theme, len(svg) // 1024, 'KB')
    from art import Art, THEMES, black; from rows import wrap       # the line under the poster
    many = f'my {len(ALL)}' if len(ALL) <= 300 else 'my last 300'; say = f'My name, written in the titles of {many} accepted pull requests. Every title is there exactly once.'
    for theme in THEMES:
        for phone in (False, True):
            a = Art(400 if phone else 846, theme); w = 15.5; y = 13     # first the caption of the poster, then his line
            for l in wrap(say, w, a.w): a.t(l, w, 0, y, 'body', 'soft'); y += 21
            y += 27; line = 'You bring the problem. I bring it back as software.'; z = 29 if phone else min(30, a.w / black(100).width(line, 1)); L = ['You bring the problem.', 'I bring it back as software.'] if phone else [line]; z = min(z, *(a.w / black(100).width(l, 1) for l in L)); [a.t(l, z, 0, y + i * z * 1.16, 'black') for i, l in enumerate(L)]; y += (len(L) - 1) * z * 1.16
            (OUT / f'caption-{"phone-" if phone else ""}{theme}.svg').write_text(a.svg(y + 8, say + ' ' + line))
