# Work and For fun with pictures: one row for every piece of work. python rows.py <folder>
from art import *
import base64, math
HERE = pathlib.Path(__file__).resolve().parent
ICON = json.loads((HERE / 'icons.json').read_text())
DRAWN = {'phone': 'M7 1.500h10a2 2 0 0 1 2 2v17a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2v-17a2 2 0 0 1 2-2zm0 3v13h10v-13z', 'paper': 'M6 2h8l5 5v14a1 1 0 0 1-1 1H6a1 1 0 0 1-1-1V3a1 1 0 0 1 1-1zm2 8v1.600h8V10zm0 4v1.600h8V14zm0 4v1.600h5V18z', 'search': 'M10 2a8 8 0 1 0 4.900 14.300l5.400 5.400 1.400-1.400-5.400-5.400A8 8 0 0 0 10 2zm0 2.400a5.600 5.600 0 1 1 0 11.200 5.600 5.600 0 0 1 0-11.200z',
         'robot': 'M11 1h2v3h5a3 3 0 0 1 3 3v9a3 3 0 0 1-3 3H6a3 3 0 0 1-3-3V7a3 3 0 0 1 3-3h5zM8 9a2 2 0 1 0 0 4 2 2 0 0 0 0-4zm8 0a2 2 0 1 0 0 4 2 2 0 0 0 0-4zM7 21h10v2H7z', 'Kaggle': 'M18.825 23.859c-.022.092-.117.141-.281.141h-3.139c-.187 0-.351-.082-.492-.248l-5.178-6.589-1.448 1.374v5.111c0 .235-.117.352-.351.352H5.505c-.236 0-.354-.117-.354-.352V.353c0-.233.118-.353.354-.353h2.431c.234 0 .351.12.351.353v14.343l6.203-6.272c.165-.165.33-.246.495-.246h3.239c.144 0 .236.06.285.18.046.149.034.255-.036.315l-6.555 6.344 6.836 8.507c.095.104.117.208.07.358', 'person': 'M12 2a5 5 0 1 0 0 10 5 5 0 0 0 0-10zM3 22c0-5 4-8 9-8s9 3 9 8z', 'window': 'M3 4h18a1 1 0 0 1 1 1v14a1 1 0 0 1-1 1H3a1 1 0 0 1-1-1V5a1 1 0 0 1 1-1zm1 5v9h16V9z', 'mail': 'M3 5h18a1 1 0 0 1 1 1v12a1 1 0 0 1-1 1H3a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1zm1.200 2 7.800 6 7.800-6z'}
def b64(n): return 'data:image/webp;base64,' + base64.b64encode((HERE / 'pic' / n).read_bytes()).decode()
def icon(name, x, y, z, fill, extra=''): d = DRAWN.get(name) or ICON[name][1]; return f'<path fill-rule="evenodd" d="{d}" fill="{fill}"{extra} transform="translate({num(x)} {num(y)}) scale({num(z / 24, 3)})"/>'
def wrap(s, z, w, font='body'):
    out = ['']
    for q in s.split():
        if FONTS[font].width((out[-1] + ' ' + q).strip(), z) <= w: out[-1] = (out[-1] + ' ' + q).strip()
        else: out.append(q)
    return out
WORK = {'clients': ('Solving client problems', 'At TensorFold I turn everyday company problems into AI products: monitoring, document review, answers from company data and office agents.', 'At TensorFold I turn everyday company problems into AI products that people use at work.'),
        'plugin': ('Google Workspace plugin', 'Lets AI agents in OpenClaw work with Gmail, Calendar, Drive, Contacts, Tasks and Sheets.', 'AI agents that work with Gmail, Calendar, Drive and more.'),
        'source': ('Open source', 'I fix and improve tools that many people use, like pointblank, great-tables and MTEB.', 'I fix and improve tools that many people use.'),
        'islah': ('Islah', 'An investing app for shareholders on the Pakistan Stock Exchange. I am the founder and lead developer.', 'An investing app for the Pakistan Stock Exchange. I am the founder and lead developer.')}
FUN = {'campus': ('Islamia College in 3D', 'Walk through a century-old campus in the browser.'), 'dastarkhwan': ('DastarKhwan', 'A dinner-table game for many players, made in 90 minutes.')}
def run(d, col, dur, beg=0, r=5): return f'<circle r="{r}" fill="{col}"><animateMotion dur="{dur}s" begin="-{beg}s" repeatCount="indefinite" path="{d}"/></circle>'
def art(a, k, x, y, w, h):                                  # the drawing of a piece of work, in the box x y w h, directly on the card
    c = a.c; dark = a.theme == 'dark'; V, G, O, R = ('#a77bff', '#3ddc97', '#ffb454', '#ff6b6b') if dark else ('#8250df', '#1a9e6b', '#d97706', '#e5484d'); dot = c['ink']
    if k == 'clients':                                      # a knot becomes a straight line
        s = min(w / 400, h / 170); X, Y = x + (w - 400 * s) / 2, y + (h - 170 * s) / 2; d = 'M8 92C30 20 96 14 104 70S46 150 40 96 108 18 134 62 88 156 74 112 128 40 160 84 122 152 110 122 158 70 184 96C200 112 206 85 232 85H338'
        a.defs.append(f'<linearGradient id="kn" gradientUnits="userSpaceOnUse" x1="0" x2="340" y1="0" y2="0"><stop stop-color="{R}"/><stop offset=".45" stop-color="{O}"/><stop offset=".72" stop-color="{V}"/><stop offset="1" stop-color="{G}"/></linearGradient>')
        a.raw(f'<g transform="translate({num(X)} {num(Y)}) scale({num(s, 3)})"><path d="{d}" fill="none" stroke="url(#kn)" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>{run(d, dot, 6)}{run(d, dot, 6, 3)}<g class="ok"><circle cx="362" cy="85" r="26" fill="{G}"/><path d="M350 86l9 9 16-19" fill="none" stroke="{c["panel"]}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></g></g>'); a.css.append(f'.ok{{transform-origin:362px 85px;animation:ok 3s ease-in-out infinite}}@keyframes ok{{0%,80%{{transform:scale(1)}}90%{{transform:scale(1.140)}}100%{{transform:scale(1)}}}}')
    if k == 'plugin':                                       # six services and one agent
        cx, cy, rx, ry = x + w / 2, y + h / 2, w * .36, h * .33; z = 24 if w < 230 else 34; P = [(-1, -1), (0 - 1.18, 0), (-1, 1), (1, -1), (1.18, 0), (1, 1)]
        for i, (n, (ux, uy)) in enumerate(zip(('Gmail', 'Calendar', 'Drive', 'person', 'Tasks', 'Sheets'), P)):
            px, py = cx + ux * rx, cy + uy * ry; col = '#4c8dff' if n == 'person' else ICON[n][0]; d = f'M{num(px)} {num(py)}Q{num(cx + ux * rx * .35)} {num(py)} {num(cx)} {num(cy)}'; a.raw(f'<path d="{d}" fill="none" stroke="{c["line"]}" stroke-width="3"/>{run(d, col, 2.4, i * .4, 4)}<circle cx="{num(px)}" cy="{num(py)}" r="{num(z * .82)}" fill="{c["panel"]}"/>{icon(n, px - z / 2, py - z / 2, z, col)}')
        r = z * 1.05; a.raw(f'<circle cx="{num(cx)}" cy="{num(cy)}" r="{num(r)}" fill="{PURPLE}"/>{icon("robot", cx - z * .6, cy - z * .62, z * 1.2, "#fff")}')
    if k == 'source':                                       # branches come back into the main line
        m = y + h * .80; e = 14; a.raw(f'<path d="M{num(x + e)} {num(m)}H{num(x + w - e)}" stroke="{V}" stroke-width="6" stroke-linecap="round"/>')
        for i, (f, t, up, col) in enumerate(((.08, .46, .62, O), (.26, .68, .32, G), (.52, .92, .56, '#4aa3ff'))):
            x0, x1, yy = x + w * f, x + w * t, m - h * up; b = min(26, (x1 - x0) * .2); d = f'M{num(x0)} {num(m)}C{num(x0 + b)} {num(m)} {num(x0 + b * .4)} {num(yy)} {num(x0 + b * 1.5)} {num(yy)}H{num(x1 - b * 1.5)}C{num(x1 - b * .4)} {num(yy)} {num(x1 - b)} {num(m)} {num(x1)} {num(m)}'
            a.raw(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="5"/><circle cx="{num((x0 + x1) / 2)}" cy="{num(yy)}" r="8" fill="{c["panel"]}" stroke="{col}" stroke-width="5"/><circle cx="{num(x1)}" cy="{num(m)}" r="9" fill="{V}" stroke="{c["panel"]}" stroke-width="4"/>{run(d, dot, 3.4 + i * .7, i)}')
    if k == 'islah':                                        # candles, from the left edge of the card to the right
        import random; rnd = random.Random(12); n = 22 if w < 420 else 46; st = w / n; v, L = .16, []
        for i in range(n): o = v; v = max(.06, min(.93, v + (rnd.random() - .40) * .15 + (.012 if i < n - 4 else .02))); L.append((o, v, max(o, v) + rnd.random() * .06, min(o, v) - rnd.random() * .06))
        lo_, hi_ = min(q[3] for q in L), max(q[2] for q in L); L = [tuple((v - lo_) / (hi_ - lo_) for v in q) for q in L]     # the chart uses the whole height
        Y = lambda q: y + h - q * h
        for g in (.25, .5, .75): a.raw(f'<path d="M{num(x)} {num(Y(g))}H{num(x + w)}" stroke="{c["line"]}" stroke-width="1.5" stroke-dasharray="2 7" stroke-linecap="round"/>')
        for i, (o, q, hi, lo) in enumerate(L):
            cx = x + (i + .5) * st; col = G if q >= o else R; last = ' class="now"' if i == n - 1 else ''; op = num(.35 + .65 * i / n, 2); a.raw(f'<g{last} opacity="{op}"><path d="M{num(cx)} {num(Y(hi))}V{num(Y(lo))}" stroke="{col}" stroke-width="2"/><rect x="{num(cx - st * .32)}" y="{num(Y(max(o, q)))}" width="{num(st * .64)}" height="{num(max(3, abs(q - o) * h))}" rx="2" fill="{col}"/></g>')
        a.css.append('.now{animation:now 1.800s ease-in-out infinite}@keyframes now{50%{opacity:.25}}')
def sketch(a, k, x, y, z):                                   # small drawings on a 86 x 86 tile
    o = f'<g transform="translate({num(x)} {num(y)}) scale({num(z / 86, 3)})">'
    if k == 'campus':
        a.css.append('.sec{transform-origin:43px 37px;animation:sec 12s linear infinite}@keyframes sec{to{transform:rotate(360deg)}}'); brick, dark, light = '#c4623a', '#8f3f22', '#ffd98a'
        dome = lambda cx, by, r, c: f'<path d="M{cx - r} {by}q0 {-r * 1.15} {r} {-r * 1.5}q{r} {r * .35} {r} {r * 1.5}z" fill="{c}"/><path d="M{cx} {by - r * 1.5}v-5" stroke="{c}" stroke-width="1.8"/>'
        win = lambda px, py, w, h: f'<path d="M{px} {py + h}v{-h + w / 2}a{w / 2} {w / 2} 0 0 1 {w} 0v{h - w / 2}z" fill="{light}"/>'
        a.raw(o + f'<rect width="86" height="86" rx="16" fill="#1b2a5c"/><circle cx="70" cy="15" r="6" fill="#fff3cf"/><rect x="6" y="52" width="74" height="22" fill="{brick}"/><rect x="6" y="50" width="74" height="3" fill="{dark}"/>' + dome(14, 50, 7, '#e2b48a') + dome(72, 50, 7, '#e2b48a') + f'<rect x="31" y="24" width="24" height="50" fill="{brick}"/><rect x="29" y="22" width="28" height="3.5" fill="{dark}"/><rect x="29" y="49" width="28" height="3" fill="{dark}"/>' + dome(43, 22, 9, '#e2b48a') + '<circle cx="43" cy="37" r="8.5" fill="#fffaf0"/><path d="M43 37v-5" stroke="#2a1a14" stroke-width="1.8" stroke-linecap="round"/><path class="sec" d="M43 37v-6.500" stroke="#c4302b" stroke-width="1.200" stroke-linecap="round"/>' + ''.join(win(p, 57, 5, 11) for p in (10, 18, 61, 69)) + win(38, 57, 10, 17) + '<rect y="74" width="86" height="12" fill="#2f7a45"/><rect y="70" width="86" height="16" rx="16" fill="#2f7a45"/></g>')
    else:
        a.css.append('.lid2{transform-origin:43px 52px;animation:ld 6s ease-in-out infinite}@keyframes ld{0%,50%,100%{transform:none}62%,86%{transform:translate(7px,-13px) rotate(13deg)}}.stm{animation:sm 6s ease-in-out infinite;opacity:0}@keyframes sm{0%,58%,100%{opacity:0}72%{opacity:.9}}')
        a.raw(o + '<rect width="86" height="86" rx="16" fill="#8c2130"/><g fill="#e2a24a" opacity=".55">' + ''.join(f'<path d="M{px} {py - 3}l1.500 1.800 1.800 1.200-1.800 1.200-1.500 1.800-1.500-1.800-1.800-1.200 1.800-1.200z"/>' for px, py in ((13, 14), (43, 12), (73, 14), (13, 76), (43, 78), (73, 76))) + '</g><ellipse cx="43" cy="62" rx="31" ry="7.500" fill="#5b111d"/><ellipse cx="43" cy="59" rx="31" ry="7.500" fill="#fff6e4"/><path d="M22 57q3-12 21-12t21 12q-9 4-21 4t-21-4z" fill="#f2b84b"/><g fill="#c9572b"><circle cx="34" cy="52" r="3"/><circle cx="45" cy="50" r="3.300"/><circle cx="54" cy="54" r="2.800"/></g><path class="stm" d="M34 40q-4-5 0-9t0-9M45 38q-4-5 0-9t0-9" fill="none" stroke="#fff" stroke-width="2.400" stroke-linecap="round"/><g class="lid2"><path d="M16 56q0-27 27-27t27 27z" fill="#cfd6df"/><path d="M22 53q2-19 18-20-11 6-12 20z" fill="#fff" opacity=".75"/><rect x="13" y="54" width="60" height="4.500" rx="2.200" fill="#9aa5b3"/><circle cx="43" cy="27" r="4" fill="#9aa5b3"/></g></g>')
if __name__ == '__main__':
    out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
    for theme in THEMES:
        for phone in (False, True):
            tail = f'{"phone-" if phone else ""}{theme}.svg'; W = 400 if phone else 846
            for k, (t, long, short) in WORK.items():
                half = k in ('plugin', 'source'); w = (200 if phone else 423) if half else W; a = Art(w, theme); x0, x1 = (0, w - 4) if k == 'plugin' else (4, w) if k == 'source' else (0, w); bw = x1 - x0; text = short if phone else long; zt, zb, p = (21, 16, 16) if half and phone else (25, 16.5, 22) if phone else (26, 16.5, 28); T = wrap(t, zt, bw - 2 * p, 'black')
                if k == 'clients' and not phone: h = 196; T, L = [t], wrap(text, zb, 400); box = (430, 14, 400, h - 28); ty = h / 2 - (34 + len(L) * 24) / 2 + 22
                elif k == 'islah' and not phone: h = 236; T, L = [t], wrap(text, zb, 470); box = (24, 84, W - 48, h - 104); ty = 46
                else: L = wrap(text, zb, bw - 2 * p); ah = 118 if half and phone else 150; box = (x0 + 8, 12, bw - 16, ah - 12); ty = ah + 34; high = lambda q: len(wrap(WORK[q][0], zt, bw - 2 * p, 'black')) * zt * 1.12 + len(wrap(WORK[q][2 if phone else 1], zb, bw - 2 * p)) * 23.5; h = ty + max(high(q) for q in (('plugin', 'source') if half else (k,)))     # neighbours are equally high
                a.r(x0 + .75, .75, bw - 1.5, h - 1.5, 'panel', 16, f' stroke="{a.c["line"]}" stroke-width="1.5"'); art(a, k, *box)
                for q in T: a.t(q, zt, x0 + p, ty, 'black'); ty += zt * 1.12
                for q in L: a.t(q, zb, x0 + p, ty + 3, 'body', 'soft'); ty += 23.5
                (out / f'work-{k}-{tail}').write_text(a.svg(h + 8, f'{t}. {long}'))
            for n, (k, (t, text)) in enumerate(FUN.items()):      # two stand in one line, each 50 % wide
                w = 200 if phone else 423; a = Art(w, theme); h = 214 if phone else 122; x0, x1 = (0, w - 4) if n == 0 else (4, w); a.r(x0 + .75, .75, x1 - x0 - 1.5, h - 1.5, 'panel', 16, f' stroke="{a.c["line"]}" stroke-width="1.5"'); z = 58 if phone else 86; ix, iy = x0 + (16 if phone else 18), 16 if phone else 18; sketch(a, k, ix, iy, z)
                tx, tw, zt, zb = (x0 + 16, x1 - x0 - 28, 20, 15.5) if phone else (x0 + 122, x1 - x0 - 138, 20, 15); T, L = wrap(t, zt, tw, 'black'), wrap(text, zb, tw); y = 102 if phone else h / 2 - (len(T) * 23 + len(L) * 20) / 2 + 17
                for q in T: a.t(q, zt, tx, y, 'black'); y += 23
                for q in L: a.t(q, zb, tx, y + 1, 'body', 'soft'); y += 20
                (out / f'fun-{k}-{tail}').write_text(a.svg(h, f'{t}. {text}'))
    print('rows', sum(f.stat().st_size for f in out.glob('*-*.svg')) // 1024, 'KB')
