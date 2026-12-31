# Say hello: he sits at his laptop and letters fly in; under it one solid key for every link. Also the headings of the page.
# python desk.py <folder>
from art import *
from rows import b64, icon
LINKS = [('portfolio', 'Portfolio', 'window'), ('cv', 'CV', 'paper'), ('linkedin', 'LinkedIn', 'LinkedIn'), ('kaggle', 'Kaggle', 'Kaggle'), ('email', 'Email', 'mail')]
def tile(theme, phone): w = 80 if phone else 169.2; a = Art(w, theme); a.raw('<g>'); return a, w     # free-standing pieces: no thin lines where two pictures meet
def desk(theme, phone):
    a = Art(400 if phone else 846, theme); W = a.w; dark = theme == 'dark'; H = 372 if phone else 316; dh = 262 if phone else 300; dw = dh * 443 / 688; dx = 20 if phone else 46; dy = H - dh - 12; edge = '#c4a7ff' if dark else '#3b2280'
    a.raw(f'<path d="M0 {H - 15}H{W}" stroke="{a.c["line"]}" stroke-width="2.5" stroke-linecap="round"/><ellipse cx="{num(dx + dw / 2)}" cy="{H - 14}" rx="{num(dw * .56)}" ry="5" fill="{a.c["line"]}"/><g class="sit"><image href="{b64("desk-dark.webp" if dark else "desk.webp")}" x="{num(dx)}" y="{num(dy)}" width="{num(dw)}" height="{dh}"/></g>'); a.css.append('.sit{animation:sit 3.200s ease-in-out infinite}@keyframes sit{50%{transform:translateY(-1.600px)}}')
    tx, ty = dx + dw * .20, dy + dh * .42; sx = W + 40
    for i, (y0, col) in enumerate(((30, '#ffffff'), (120, '#ffe08a'), (70, '#d9c7ff'), (150, '#b8f0d4'))): a.raw(f'<g opacity="0"><g transform="translate(-17 -12)"><rect width="34" height="24" rx="4" fill="{col}" stroke="#3b2280" stroke-width="2"/><path d="M2 3l15 11 15-11" fill="none" stroke="#3b2280" stroke-width="2"/></g><animateMotion dur="8s" begin="{i * 2 - 8}s" repeatCount="indefinite" calcMode="spline" keyTimes="0;.42;1" keyPoints="0;1;1" keySplines=".4 0 .5 1;0 0 1 1" path="M{sx} {y0 + (150 if phone else 60)}C{num(W * .8)} {y0 + (90 if phone else -40)} {num(tx + 130)} {num(ty - 110)} {num(tx)} {num(ty)}"/><animate attributeName="opacity" dur="8s" begin="{i * 2 - 8}s" repeatCount="indefinite" values="1;1;0;0" keyTimes="0;.39;.42;1"/></g>')
    if phone: a.t('Write to me.', 52, -2, 44, 'black'); a.t('A project, a job or just a question.', 18, 0, 76, 'body', 'soft')
    else: x = 312; a.t('Write to me.', 80, x - 3, 142, 'black'); [a.t(l, 21, x, 184 + i * 29, 'body', 'soft') for i, l in enumerate(('A project, a job or just a question:', 'every letter lands on this laptop.'))]
    return a.svg(H, 'Say hello: Fayaz Noor sits at his laptop and letters fly to him')
KEYS = {'portfolio': ('#8250df', '#5a32a8', '#fff'), 'cv': ('#f0743e', '#b04a1c', '#fff'), 'linkedin': ('#0a66c2', '#06437f', '#fff'), 'kaggle': ('#20beff', '#0b83b5', '#04212e'), 'email': ('#1fa97c', '#107053', '#fff')}
def desk_tile(theme, phone, i):                             # solid keys, each link in its own colour; one after the other is pressed
    h = 80 if phone else 72; a, w = tile(theme, phone); k, t, ic = LINKS[i]; face, side, ink = KEYS[k]; m = 3 if phone else 6; r = 11 if phone else 13; b = h - 21; z = 21
    a.r(m, 13, w - 2 * m, b, side, r); a.raw(f'<g class="key" style="animation-delay:{num(i * 1.1 + 1, 1)}s">'); a.r(m, 8, w - 2 * m, b, face, r); a.raw(f'<path d="M{m + r} 10H{num(w - m - r)}" stroke="#fff" stroke-width="2" stroke-linecap="round" opacity=".38"/>')
    if phone: a.raw(icon(ic, w / 2 - z / 2, 16, z, ink)); a.t(t, 14.5, w / 2, 55, 'bold', ink, 'middle')
    else: u = FONTS['bold'].width(t, 18.5); x = (w - u - z - 10) / 2; a.raw(icon(ic, x, 8 + (b - z) / 2, z, ink)); a.t(t, 18.5, x + z + 10, 8 + b / 2 + 6.6, 'bold', ink)
    a.raw('</g></g>')
    a.css.append('.key{animation:key 6.500s ease-in-out infinite}@keyframes key{0%,9%,100%{transform:none}3%,5%{transform:translateY(4px)}}'); return a.svg(h, t)
HEADS = {'work': 'Work', 'fun': 'For fun', 'stats': 'Stats', 'hello': 'Say hello'}
if __name__ == '__main__':
    out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
    for theme in THEMES:
        for k, t in HEADS.items(): z = 34; a = Art(round(black(100).width(t, z)) + 6, theme); a.t(t, z, 0, 28, 'black'); (out / f'head-{k}-{theme}.svg').write_text(a.svg(38, t))
        for phone in (False, True):
            tail = f'{"phone-" if phone else ""}{theme}.svg'; (out / f'desk-scene-{tail}').write_text(desk(theme, phone)); [(out / f'desk-{LINKS[i][0]}-{tail}').write_text(desk_tile(theme, phone, i)) for i in range(5)]
