# The live line: the newest accepted pull request and the commits of today. python now.py counts.json <folder>
# pulls.json feeds the moving drawing on fayaznoor.com. now.json says which pull request it is; fayaznoor.com/latest-pull-request reads it and sends the visitor there.
from art import *
def ago(c):                                                 # how long before the count it was accepted
    m = int((datetime.fromisoformat(c['at']) - datetime.fromisoformat(c['now']['at'].replace('Z', '+00:00'))).total_seconds() // 60)
    n, w = (m, 'minute') if m < 60 else (m // 60, 'hour') if m < 1440 else (m // 1440, 'day'); return 'just now' if m < 2 else f'{n} {w}{"" if n == 1 else "s"} ago'
def face(a, c, x, y, z):                                    # the picture of the project, or its first letter
    a.defs.append(f'<clipPath id="fa"><rect x="{num(x)}" y="{num(y)}" width="{z}" height="{z}" rx="{num(z * .24)}"/></clipPath>')
    if c['now']['picture']: a.r(x, y, z, z, '#ffffff', z * .24); a.raw(f'<image href="{c["now"]["picture"]}" x="{num(x)}" y="{num(y)}" width="{z}" height="{z}" clip-path="url(#fa)"/>')
    else: a.r(x, y, z, z, PURPLE, z * .24); a.t(c['now']['repo'][0].upper(), z * .56, x + z / 2, y + z * .7, 'black', '#fff', 'middle')
def title(c): return headline(c['now']['title'])
def commits(c): return 'commit today' if c['today'] == 1 else 'commits today'
def card(a, x, y, w, h, fill='panel', rx=16): a.r(x + .75, y + .75, w - 1.5, h - 1.5, fill, rx, f' stroke="{a.c["line"]}" stroke-width="1.5"')
LABEL = 'My latest accepted pull request, and the number of my commits today, counted live.'
def strip(c, theme, phone):
    a = Art(400 if phone else 846, theme); W = a.w; n = str(c['today']); H = 128 if phone else 66; card(a, 0, 0, W, H, rx=H / 2 if not phone else 18); u = FONTS['black'].width(n, 30); v = FONTS['bold'].width(commits(c), 16.5); gx = 26
    a.raw(f'<circle class="ring" cx="{gx + 5}" cy="33" r="7" fill="none" stroke="#2ecc8f" stroke-width="2"/><circle cx="{gx + 5}" cy="33" r="6" fill="#2ecc8f"/>'); a.css.append(f'.ring{{transform-origin:{gx + 5}px 33px;animation:ring 2.400s ease-out infinite}}@keyframes ring{{0%{{transform:scale(1);opacity:.9}}80%,100%{{transform:scale(2.500);opacity:0}}}}')
    if phone: a.t(n, 30, gx + 28, 43.5, 'black', 'hot'); a.t(commits(c), 16.5, gx + 37 + u, 39, 'bold'); a.r(20, 64, W - 40, 1.5, 'line'); face(a, c, 20, 78, 34); a.t(f'{c["now"]["repo"]}, {ago(c)}', 14, 66, 90, 'body', 'soft'); a.t(fit(title(c), 'bold', 15.5, W - 86), 15.5, 66, 110, 'bold')
    else: nx = W - 28 - v - 10 - u; a.t(n, 30, nx, 43.5, 'black', 'hot'); a.t(commits(c), 16.5, nx + u + 10, 39, 'bold'); a.r(nx - 24, 17, 1.5, 32, 'line'); face(a, c, 58, 16, 34); a.t(f'Latest accepted in {c["now"]["repo"]}, {ago(c)}', 13.5, 104, 28, 'body', 'soft'); a.t(fit(title(c), 'bold', 17, nx - 24 - 104 - 18), 17, 104, 49, 'bold')
    return a.svg(H + 2, LABEL)
if __name__ == '__main__':
    c, out = json.loads(pathlib.Path(sys.argv[1]).read_text()), pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
    (out / 'now.json').write_text(json.dumps({k: c['now'][k] for k in ('url', 'repo', 'title', 'at')}))
    (out / 'pulls.json').write_text(json.dumps(c['site'], ensure_ascii=False, separators=(',', ':')))      # read by fayaznoor.com/pulls.json
    for t in THEMES:
        for phone in (False, True): (out / f'now-strip-{"phone-" if phone else ""}{t}.svg').write_text(strip(c, t, phone))
