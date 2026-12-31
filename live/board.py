# Draws the departure board from counts.json: a wide one for computers and a narrow one for phones, each dark and light.
# python board.py counts.json <folder>
import json, pathlib, random, re, sys, unicodedata
from datetime import datetime, timedelta, timezone
from letters import Font, num
FLAP, TEXT, BOLD = Font('BigShoulders', wght=760), Font('HankenGrotesk', wght=500), Font('HankenGrotesk', wght=700)
WHITE, AMBER, PKT = '#f4f1e8', '#ffc53d', timezone(timedelta(hours=5))
THEMES = {'dark': dict(case='#1a2027', rim='#39424d', ink='#f0f3f6', soft='#a3adb8', flap='#080a0d', low='#12161b', bed='#262d35'),
          'light': dict(case='#dfe3e7', rim='#b4bcc5', ink='#14181d', soft='#4b5560', flap='#15181c', low='#20252b', bed='#3a4149')}
ROLL = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'
def clean(s):                                               # only letters that the flaps have
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().replace('`', '').replace('_', ' ').upper()
    return ' '.join(''.join(c if c.isalnum() or c in ' .,:;-+/#()\'"&=<>!?%*' else ' ' for c in s).split())
SMALL = {'A', 'AN', 'THE', 'OF', 'TO', 'IN', 'ON', 'AT', 'BY', 'FOR', 'AND', 'OR', 'WITH', 'WITHOUT', 'FROM', 'WHEN', 'AS', 'IS', 'ARE', 'BEFORE', 'AFTER', 'THAT', 'OTHER', 'INTO', 'LARGE', 'NOT'}
def headline(s, n):                                         # 'fix(import): skip ...' -> 'SKIP ...', and no loose small word at the end
    s = re.sub(r'^\s*(\[[^\]]*\]\s*)?\w+(\([^)]*\))?!?:\s+', '', s); w = cut(clean(s), n).split()
    while len(w) > 2 and len(clean(s)) > n and w[-1].strip('(') in SMALL: w.pop()
    return ' '.join(w)
def cut(s, n):                                              # shorten at a space, never in the middle of a word if that costs little
    if len(s) <= n: return s
    a = s[:n + 1].rsplit(' ', 1)[0]; return (a if len(a) >= n * .6 else s[:n]).rstrip(' ,:;-(')

class Board:
    def __init__(s, w, theme): s.w, s.c, s.rng = w, THEMES[theme], random.Random(7); s.back, s.top, s.flips, s.glyph, s.shade, s.bed, s.seams = [], [], [], {}, [], [], []
    def g(s, ch, size):                                     # every letter once, then only pointed at
        k = f'{size:g}_{ord(ch)}'.replace('.', '-')
        if k not in s.glyph: s.glyph[k] = FLAP.path(ch, size, x=0, y=size * .36, anchor='middle')
        return 'g' + k
    def cells(s, text, n, x, y, cw, ch, size, color=WHITE, right=False, wave=0):    # one row of flaps
        text = (text.rjust(n) if right else text.ljust(n))[:n]; g = max(1, cw * .09); body = ''
        for i in range(n): s.back.append(f'M{num(x + i * cw)} {num(y)}h{num(cw - g)}v{num(ch)}h-{num(cw - g)}z')
        s.shade += [f'M{num(x + i * cw)} {num(y + ch / 2)}h{num(cw - g)}v{num(ch / 2)}h-{num(cw - g)}z' for i in range(n)]
        for i, t in enumerate(text):
            cx, cy = x + i * cw + (cw - g) / 2, y + ch / 2
            if t != ' ': body += f'<use href="#{s.g(t, size)}" x="{num(cx)}" y="{num(cy)}"/>'
            if t != ' ' or s.rng.random() < .12:            # the flap that turns over it: another letter for a moment
                d = 1.5 + wave + i * .035 + s.rng.random() * .25
                s.flips.append(f'<g style="animation-delay:{num(d, 2)}s"><rect x="{num(x + i * cw)}" y="{num(y)}" width="{num(cw - g)}" height="{num(ch)}"/><use href="#{s.g(s.rng.choice(ROLL), size)}" x="{num(cx)}" y="{num(cy)}" fill="{color}"/></g>')
        s.top.append(f'<g fill="{color}">{body}</g>')
        s.seams.append(f'M{num(x)} {num(y + ch / 2)}h{num(n * cw - g)}'); s.bed.append(f'M{num(x - 1)} {num(y - 1)}h{num(n * cw - g + 2)}v{num(ch + 2)}h-{num(n * cw - g + 2)}z')
    def say(s, t, size, x, y, soft=False, anchor='start', font=None): s.top.append(f'<path fill="{s.c["soft" if soft else "ink"]}" d="{(font or (TEXT if soft else BOLD)).path(t, size, x=x, y=y, anchor=anchor)}"/>')
    def lamps(s, n, best, x, y, w, h):                      # a strip of lamps, as long as the number is big
        k = int(w // 6); on = max(1, round(k * n / best)) if n else 0
        for a, b, col, o in ((0, on, AMBER, 1), (on, k, s.c['soft'], .28)): s.top.append(f'<path fill="{col}" opacity="{o}" d="{"".join(f"M{num(x + i * 6)} {num(y)}h4v{h}h-4z" for i in range(a, b))}"/>')
    def svg(s, h, title):
        c, w = s.c, s.w
        css = '.f g{opacity:0;transform-box:fill-box;transform-origin:center;animation:f 17s linear infinite}@keyframes f{0%{opacity:1;transform:scaleY(0)}.7%{opacity:1;transform:scaleY(1)}1.5%{opacity:1;transform:scaleY(1)}2.2%{opacity:1;transform:scaleY(0)}2.21%,100%{opacity:0;transform:scaleY(0)}}@media(prefers-reduced-motion:reduce){.f g{animation:none}}'
        defs = ''.join(f'<path id="g{k}" d="{d}"/>' for k, d in s.glyph.items())
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {num(h)}" width="{w}" height="{num(h)}" role="img"><title>{title}</title><style>{css}</style><defs>{defs}</defs>'
                f'<rect x="1" y="1" width="{w - 2}" height="{num(h - 2)}" rx="14" fill="{c["case"]}" stroke="{c["rim"]}" stroke-width="2"/>'
                f'<path fill="{c["bed"]}" d="{"".join(s.bed)}"/><path fill="{c["flap"]}" d="{"".join(s.back)}"/><path fill="{c["low"]}" d="{"".join(s.shade)}"/>{"".join(s.top)}<g class="f" fill="{c["flap"]}">{"".join(s.flips)}</g><path d="{"".join(s.seams)}" stroke="#000" stroke-width=".9" stroke-opacity=".5" fill="none"/></svg>')

def draw(c, theme, phone):
    W = 400 if phone else 846; b = Board(W, theme); M = 18 if phone else 24; I = W - 2 * M; at = datetime.fromisoformat(c['at']).astimezone(PKT); y = M
    day = lambda t: datetime.fromisoformat(t.replace('Z', '+00:00')).astimezone(PKT).strftime('%d %b').upper()
    stamp = f'Counted {at.day} {at:%b %Y, %H:%M}, Peshawar time'
    # the four big numbers
    big = [(c['pulls'], 'accepted pull requests'), (c['projects'], 'open-source projects helped'), (c['own'], 'projects of my own' if c['private'] else 'public projects of my own'), (len(c['languages']), 'programming languages')]
    cols = 2 if phone else 4; cw, ch = (33, 48) if phone else (37, 56); step = I / cols if phone else 0; xs = [M + i % 2 * (I / 2 + 4) for i in range(4)] if phone else [M, M + 232, M + 435, M + 631]
    for i, (n, label) in enumerate(big):
        yy = y + (i // cols) * (ch + 40); d = max(len(str(n)), 3 if i == 0 else 2)
        b.cells(str(n), d, xs[i], yy, cw, ch, ch * .84, AMBER if i == 0 else WHITE, right=True, wave=i * .12); b.say(label, 12.5 if phone else 13.5, xs[i], yy + ch + 19, soft=True)
    y += ((ch + 40) * 2 if phone else ch + 40) + 10
    def head(t, note=''):
        nonlocal y; b.say(t, 16 if phone else 17, M, y + 14)
        if note and not phone: b.say(note, 12.5, W - M, y + 14, soft=True, anchor='end')
        y += 25
    # the newest departures
    fw = I / 29 if phone else I / 66; fh = 21 if phone else 20.5; fs = 18.2 if phone else 18
    head('Latest accepted work', stamp)
    for i, (t, project, title) in enumerate(c['latest'][:4 if phone else 5]):
        w = .3 + i * .1; p = cut(clean(project.replace('-', ' ')), 22 if phone else 16)
        b.cells(day(t), 6, M, y, fw, fh, fs, wave=w)
        if phone: b.cells(p, 22, M + 7 * fw, y, fw, fh, fs, AMBER, wave=w); y += fh + 3; b.cells(headline(title, 29), 29, M, y, fw, fh, fs, wave=w); y += fh + 10
        else: b.cells(p, 16, M + 7 * fw, y, fw, fh, fs, AMBER, wave=w); b.cells(headline(title, 42), 42, M + 24 * fw, y, fw, fh, fs, wave=w); y += fh + 4
    y += 16
    # languages: pull requests in other people's projects, and own projects
    L = c['languages'][:10]; best = max(l[1] + l[2] for l in L); half = I if phone else (I - 34) / 2; rows = len(L) if phone else -(-len(L) // 2)
    head('Languages', 'pull requests + own projects that use it')
    for i, (l, p, o) in enumerate(L):
        x, yy, w = M + (0 if phone else i // rows * (half + 34)), y + (i % rows) * (fh + 5), .9 + (i % rows) * .1
        b.cells(clean(l), 10, x, yy, fw, fh, fs, wave=w); b.cells(str(p + o), 3, x + 10.6 * fw, yy, fw, fh, fs, AMBER, right=True, wave=w); b.lamps(p + o, best, x + 14.3 * fw, yy + fh / 2 - 5, half - 14.3 * fw, 10)
    y += rows * (fh + 5) + 17
    # tools, found in the code of my own projects
    G = [(g, t[:9]) for g, t in c['tools'].items()]; n = 2 if phone else 4; gap = 20 if phone else 21; col = (I - (n - 1) * gap) / n; k = 13; tw = col / (k + 1.5)
    head('Tools', 'found in the code of my own projects, with the number of projects')
    for a in range(0, len(G), n):
        part = G[a:a + n]; rows = max(len(t) for _, t in part)
        for i, (g, t) in enumerate(part):
            x = M + i * (col + gap); b.say(g, 12.5 if phone else 13.5, x, y + 11, soft=True)
            for r in range(rows):
                name, m = t[r] if r < len(t) else ('', ''); w = 1.4 + r * .1 + i * .15
                b.cells(cut(clean(name), k), k, x, y + 20 + r * (fh + 4), tw, fh, fs * (.92 if phone else 1), wave=w); b.cells(str(m), 1, x + (k + .5) * tw, y + 20 + r * (fh + 4), tw, fh, fs * (.92 if phone else 1), AMBER, wave=w)
        y += 20 + rows * (fh + 4) + 14
    if phone: b.say(stamp, 11.5, M, y + 8, soft=True); y += 14
    return b.svg(y + M - 14, 'Fayaz Noor: accepted pull requests, languages and tools, counted from GitHub')

if __name__ == '__main__':
    c, out = json.loads(pathlib.Path(sys.argv[1]).read_text()), pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
    assert cut('FIX: SKIP POETRY SOURCES', 20) == 'FIX: SKIP POETRY' and clean('fix(a_b): `x` <é>') == 'FIX(A B): X <E>'
    assert headline('fix(import): skip Poetry sources without a URL of the', 30) == 'SKIP POETRY SOURCES' and headline('[Docs] Fix: a', 40) == 'A'
    for t in THEMES:
        for phone in (False, True): (out / f'board-{"phone-" if phone else ""}{t}.svg').write_text(draw(c, t, phone))
    print(*(f'{f.name} {f.stat().st_size // 1024} KB' for f in sorted(out.glob('board-*.svg'))), sep='\n')
