# What every picture on the page shares: colours, letters as outlines, the purple light, the big numbers and the newest work.
import json, pathlib, random, re, sys, unicodedata
from datetime import datetime, timedelta, timezone
from functools import lru_cache
from letters import Font, num
PKT, PURPLE = timezone(timedelta(hours=5)), '#8250df'
THEMES = {'dark': dict(ground='#0d1117', ink='#f0f6fc', soft='#9198a1', wall='#3a4552', panel='#161b22', line='#2b323b', on='#0d1117', hot='#c297ff', worn='#5b6572'),
          'light': dict(ground='#ffffff', ink='#14171b', soft='#59636e', wall='#c3cad2', panel='#f3f5f7', line='#d5dbe1', on='#ffffff', hot='#8250df', worn='#aab4bf')}
@lru_cache(None)
def black(w): return Font('Archivo', wght=900, wdth=w)
FONTS = dict(body=Font('MonaSans', wght=560), bold=Font('MonaSans', wght=720), mono=Font('MartianMono', wght=420, wdth=75), monob=Font('MartianMono', wght=700, wdth=75), black=black(100))
def clean(s): return ' '.join(re.sub(r'[^\x20-\x7e]', '', unicodedata.normalize('NFKD', s).replace('\u2019', "'").replace('`', '')).split())
SMALL = set('a an the of to in on at by for and or with without from when as is are before after that other into not if its their than'.split())
def headline(s):                                            # 'fix(import): skip ...' -> 'Skip ...'
    s = clean(re.sub(r'^\s*(\[[^\]]*\]\s*)?\w+(\([^)]*\))?!?:\s+', '', s)); return s if set('_(.') & set(s.split(' ')[0]) else s[:1].upper() + s[1:]     # names of functions stay as they are
def fit(s, font, size, w):                                  # shorten at a word, and never end with a loose small word
    f = FONTS[font]; t = s
    while f.width(t, size) > w and ' ' in t: t = t.rsplit(' ', 1)[0]
    while t != s and ' ' in t and t.rsplit(' ', 1)[1].lower() in SMALL: t = t.rsplit(' ', 1)[0]
    while f.width(t, size) > w: t = t[:-1]
    return t if t == s else t.rstrip(' ,:;-(') + '...'
class Art:
    def __init__(s, w, theme): s.w, s.theme, s.c, s.out, s.defs, s.css, s.lit = w, theme, THEMES[theme], [], [], [], 0
    def raw(s, x): s.out.append(x)
    def t(s, text, size, x, y, font='body', fill='ink', anchor='start', extra=''):
        f = FONTS[font] if isinstance(font, str) else font
        s.raw(f'<path fill="{s.c.get(fill, fill)}"{extra} d="{f.path(text, size, x=x, y=y, anchor=anchor, p=2 if size < 20 else 1)}"/>'); return f.width(text, size)
    def r(s, x, y, w, h, fill, rx=0, extra=''): s.raw(f'<rect x="{num(x)}" y="{num(y)}" width="{num(w)}" height="{num(h)}"{f" rx={chr(34)}{num(rx)}{chr(34)}" if rx else ""} fill="{s.c.get(fill, fill)}"{extra}/>')
    def light(s, inner): s.raw(f'<g class="l" style="animation-delay:@{s.lit}@s">{inner}</g>'); s.lit += 1      # purple for a moment, one after the other
    def svg(s, h, label):
        T = max(12, s.lit * .8); a = lambda t: num(100 * t / T, 2)
        css = f'@keyframes l{{0%{{opacity:0}}{a(.3)}%,{a(2)}%{{opacity:1}}{a(2.6)}%,100%{{opacity:0}}}}.l{{opacity:0;animation:l {num(T)}s linear infinite}}' + ''.join(s.css) + '@media (prefers-reduced-motion:reduce){*{animation:none!important}}'
        turn = random.Random(3).sample(range(s.lit), s.lit)     # the light jumps, it does not run down a list
        body = re.sub(r'@(\d+)@', lambda m: num(1 + turn[int(m[1])] * T / max(1, s.lit), 2), ''.join(s.out))
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s.w} {num(h)}" width="{s.w}" height="{num(h)}" role="img" aria-label="{label}"><style>{css}</style><defs>{"".join(s.defs)}</defs>{body}</svg>'
def when(c): d = datetime.fromisoformat(c['at']).astimezone(PKT); return f'Counted {d.day} {d:%B %Y, %H:%M}, Peshawar time'
def numbers(a, c, y, phone):                                # four numbers, each with what it counts
    N = [(c['pulls'], 'accepted pull requests', PURPLE if a.theme == 'light' else a.c['hot']), (c['projects'], 'open-source projects', 'ink'), (c['own'], 'projects of my own' if c['private'] else 'public projects of mine', 'ink'), (len(c['languages']), 'programming languages', 'ink')]
    if phone: xs, z, dy = (0, 210), 68, 92
    else: xs, z, dy = (0, 262, 462, 672), 84, 0
    for i, (n, label, col) in enumerate(N): x, yy = xs[i % len(xs)], y + i // len(xs) * dy; a.t(str(n), z, x - 3, yy + z * .7 + 2, 'black', col); a.t(label, 14.5, x, yy + z * .7 + 22, 'body', 'soft')
    return y + z * .7 + 22 + (dy if phone else 0)
def latest(a, c, y, phone, n=4):                            # the newest accepted work, one line each (two on a phone)
    for i, (t, p, title) in enumerate(c['latest'][:n]):
        d = datetime.fromisoformat(t.replace('Z', '+00:00')).astimezone(PKT); day = f'{d.day} {d:%b}'; p = fit(p, 'monob', 12.5, 160)
        if phone: a.t(p, 13, 0, y + 13, 'monob', 'hot'); a.t(day, 12, a.w, y + 13, 'mono', 'soft', 'end'); a.t(fit(headline(title), 'body', 14.5, a.w), 14.5, 0, y + 33, 'body'); y += 48
        else: a.t(day, 12, 0, y + 14, 'mono', 'soft'); a.t(p, 12.5, 62, y + 14, 'monob', 'hot'); a.t(fit(headline(title), 'body', 15, a.w - 240), 15, 240, y + 14.5, 'body'); y += 27
    return y
def main(name, draw):
    c, out = json.loads(pathlib.Path(sys.argv[1]).read_text()), pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
    for t in THEMES:
        for phone in (False, True): f = out / f'{name}-{"phone-" if phone else ""}{t}.svg'; f.write_text(draw(c, t, phone)); print(f.name, f.stat().st_size // 1024, 'KB', end='  ')
    print()
