# Stats G, the player card: portrait, name and the big number on the card, languages and tools as the player's figures.
from art import *
import base64
FACE = base64.b64encode((pathlib.Path(__file__).resolve().parent / 'portrait.webp').read_bytes()).decode()
def draw(c, theme, phone, logo=None):                       # logo: stats_cardlogos.py draws one beside every name
    a = Art(400 if phone else 846, theme); W = a.w; cw, ch = (320, 470) if phone else (318, 480); cx = (W - cw) / 2 if phone else 0; y = 4
    a.defs.append('<linearGradient id="cg" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#a884f5"/><stop offset=".45" stop-color="#7c4ddb"/><stop offset="1" stop-color="#43229a"/></linearGradient><linearGradient id="sh"><stop stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".42"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>' + f'<clipPath id="cc"><rect x="{num(cx)}" y="{y}" width="{cw}" height="{ch}" rx="22"/></clipPath><clipPath id="ph"><path d="M{num(cx + 16)} {y + 30}a14 14 0 0 1 14 -14h{cw - 60}a14 14 0 0 1 14 14v248h-{cw - 32}z"/></clipPath>')
    a.r(cx, y, cw, ch, 'url(#cg)', 22); a.r(cx + 16, y + 16, cw - 32, 262, '#ece4ff', 14, ' clip-path="url(#ph)"')
    a.raw(f'<g clip-path="url(#ph)">' + ''.join(f'<path d="M{num(cx - 60 + i * 46)} {y + 290}l150 -290h20l-150 290z" fill="#d8c8ff"/>' for i in range(9)) + f'<image href="data:image/webp;base64,{FACE}" x="{num(cx + cw / 2 - 112)}" y="{y + 26}" width="224" height="260"/></g>')
    a.t('Fayaz Noor', 34, cx + 20, y + 318, 'black', '#ffffff'); a.t('Full-Stack AI Engineer', 17, cx + 20, y + 343, 'bold', '#e3d6ff'); big = str(c['pulls']); u = a.t(big, 92, cx + 17, y + 432, 'black', '#ffffff'); a.t('accepted', 19, cx + 30 + u, y + 398, 'bold', '#ffffff'); a.t('pull requests', 19, cx + 30 + u, y + 421, 'bold', '#ffffff') if u < 170 else a.t('pull requests', 14, cx + 30 + u, y + 421, 'bold', '#ffffff')
    a.t(f'in {c["projects"]} projects', 15, cx + 20, y + 457, 'body', '#e3d6ff')
    a.raw(f'<g clip-path="url(#cc)"><g class="sh"><rect x="{num(cx - 170)}" y="{y - 60}" width="110" height="{ch + 120}" fill="url(#sh)" transform="rotate(16 {num(cx)} {y + ch / 2})"/></g></g>'); a.css.append(f'.sh{{animation:sh 7s ease-in-out infinite}}@keyframes sh{{0%,35%{{transform:translateX(0)}}75%,100%{{transform:translateX({cw + 330}px)}}}}')
    x, w = (0, W) if phone else (cw + 38, W - cw - 38); yy = y + ch + 40 if phone else y; a.t('Languages', 24, x, yy + 19, 'black'); a.t('pull requests + projects', 13.5, x + w, yy + 18, 'body', 'soft', 'end'); yy += 38; L = c['languages'][:7] if len(c['languages']) >= 7 else c['languages']; best = L[0][1] + L[0][2]; COL = ['#8250df', '#2f81f7', '#1a9e78', '#e5703a', '#d4a72c', '#d8478f', '#5f8a9e']; rh = (ch - 38) / 7 if not phone else 48
    for i, (l, p, o) in enumerate(L):
        n = p + o; col, lx = COL[i], x
        if logo: z = 38 if phone else 42; col = logo(a, l, x, yy - 1, z); lx = x + z + 14
        lw = x + w - lx; a.t(l, 20, lx, yy + 18, 'bold'); a.t(str(n), 22, x + w, yy + 18, 'black', 'ink', 'end'); a.r(lx, yy + 28, lw, 11, 'line', 5.5); a.r(lx, yy + 28, max(11, lw * n / best), 11, col, 5.5, f' class="b" style="animation-delay:{num(i * .12, 2)}s"'); yy += rh
    a.css.append('.b{transform-box:fill-box;transform-origin:0 50%;animation:b 14s cubic-bezier(.2,.7,.2,1) infinite backwards}@keyframes b{0%,60%{transform:scaleX(1)}60.01%{transform:scaleX(0)}68%,100%{transform:scaleX(1)}}')
    more = [l for l, *_ in c['languages'][7:]]; y = (yy + 26) if phone else y + ch + 34
    G = list(c['tools'].items()); cols = 1 if phone else 2; g = 14; bw = (W - g * (cols - 1)) / cols; a.t('Tools', 24, 0, y + 19, 'black'); a.t('found in the code of my own projects', 13.5, W, y + 18, 'body', 'soft', 'end'); y += 36; TI = ['#8250df', '#2f81f7', '#1a9e78', '#e5703a']
    for r in range(0, len(G), cols) if logo else ():         # with logos: two straight columns in every box
        rows = max(-(-len(t[:9]) // 2) for _, t in G[r:r + cols])
        for i, (n, t) in enumerate(G[r:r + cols]):
            rr = -(-len(t[:9]) // 2) if phone else rows; x = i * (bw + g); h = 56 + rr * 42; a.r(x, y, bw, h, 'panel', 12); a.t(n, 16, x + 18, y + 29, 'bold', 'soft'); half = (bw - 36 - 14) / 2
            for k, (q, m) in enumerate(t[:9]):
                qx, qy = x + 18 + k % 2 * (half + 14), y + 46 + k // 2 * 42; logo(a, q, qx, qy, 32); num_w = 16 if m > 1 else 0; a.t(q, min(16, (half - 42 - num_w) / FONTS['bold'].width(q, 1)), qx + 42, qy + 21.8, 'bold'); m > 1 and a.t(str(m), 13, qx + half - 2, qy + 21, 'monob', 'soft', 'end')
        y += h + g
    for r in () if logo else range(0, len(G), cols):
        P = []
        for i, (n, t) in enumerate(G[r:r + cols]):               # chips, line by line
            px, py, pos = 18, 48, []
            for q, m in t[:9]:
                qw = FONTS['bold'].width(q, 15.5) + (FONTS['monob'].width(str(m), 12.5) + 8 if m > 1 else 0) + 22
                if px + qw > bw - 14: px = 18; py += 39
                pos.append((q, m, px, py, qw)); px += qw + 7
            P.append((n, pos, py + 48))
        h = max(p[2] for p in P)
        for i, (n, pos, _) in enumerate(P):
            x = i * (bw + g); a.r(x, y, bw, h, 'panel', 12); a.r(x + 18, y + 17, 12, 12, TI[r + i], 3); a.t(n, 16, x + 38, y + 28.5, 'bold', 'soft')
            for q, m, px, py, qw in pos: a.r(x + px, y + py, qw, 32, 'line', 8); v = a.t(q, 15.5, x + px + 11, y + py + 21.5, 'bold'); m > 1 and a.t(str(m), 12.5, x + px + 19 + v, y + py + 21, 'monob', 'soft')
        y += h + g
    if logo: a.t(when(c), 13, W, y + 9, 'body', 'soft', 'end'); return a.svg(y + 14, 'Stats: accepted pull requests, languages and tools of Fayaz Noor')
    y += 18; a.t('Latest accepted', 24, 0, y + 19, 'black'); a.t(when(c), 13.5, *((0, y + 40, 'body', 'soft') if phone else (W, y + 18, 'body', 'soft', 'end'))); y = latest(a, c, y + (56 if phone else 38), phone)
    return a.svg(y + 4, 'Stats: accepted pull requests, languages and tools of Fayaz Noor')
if __name__ == '__main__': main('card', draw)
