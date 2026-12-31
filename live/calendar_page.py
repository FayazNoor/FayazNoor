# The calendar comes alive: the 371 squares of a GitHub calendar (53 weeks x 7 days) write his name and role, dance as an equalizer, then write the number of accepted pull requests with a tick.
# No square is added or lost: all three pictures are made of the same 371 squares. The number comes from counts.json (count.py).
# python calendar_page.py counts.json <folder>
import sys, json, math, pathlib, random, numpy as np
from scipy.optimize import linear_sum_assignment
from letters import num
N, OUT = str(json.loads(pathlib.Path(sys.argv[1]).read_text())['pulls']), pathlib.Path(sys.argv[2]); OUT.mkdir(parents=True, exist_ok=True); rnd = random.Random(4)
PITCH, SQ, RX = 32, 26, 5; W, ROWS = 1692, 21; H = ROWS * PITCH - 6 + 32; X0, Y0 = 1, 16
BIG = {'F': '1111 1000 1000 1111 1000 1000 1000', 'A': '01110 10001 10001 11111 10001 10001 10001', 'Y': '10001 10001 10001 01110 00100 00100 00100', 'Z': '11111 00001 00010 00100 01000 10000 11111', 'N': '10001 11001 11001 10101 10011 10011 10001', 'O': '01110 10001 10001 10001 10001 10001 01110', 'R': '11110 10001 10001 11110 10100 10010 10001',
       '2': '01110 10001 00001 00110 01000 10000 11111', '6': '01110 10000 10000 11110 10001 10001 01110',
       '0': '01110 10001 10001 10001 10001 10001 01110', '1': '00100 01100 00100 00100 00100 00100 01110', '3': '11110 00001 00001 01110 00001 00001 11110', '4': '00010 00110 01010 10010 11111 00010 00010', '5': '11111 10000 11110 00001 00001 10001 01110', '7': '11111 00001 00010 00010 00100 00100 00100', '8': '01110 10001 10001 01110 10001 10001 01110', '9': '01110 10001 10001 01111 00001 00001 01110'}
SMALL = {'A': '0110 1001 1111 1001 1001', 'C': '0111 1000 1000 1000 0111', 'E': '1111 1000 1110 1000 1111', 'F': '1111 1000 1110 1000 1000', 'G': '0111 1000 1011 1001 0111', 'I': '1 1 1 1 1', 'K': '1001 1010 1100 1010 1001', 'L': '1000 1000 1000 1000 1111', 'N': '1001 1101 1011 1001 1001', 'R': '1110 1001 1110 1010 1001', 'S': '0111 1000 0110 0001 1110', 'T': '111 010 010 010 010', 'U': '1001 1001 1001 1001 0110', '-': '00 00 11 00 00', ' ': '0 0 0 0 0'}
TINY = {'P': '110 101 110 100 100', 'U': '101 101 101 101 111', 'L': '100 100 100 100 111', 'R': '110 101 110 101 101', 'E': '111 100 110 100 111', 'Q': '010 101 101 110 011', 'S': '011 100 010 001 110', 'T': '111 010 010 010 010', ' ': '0 0 0 0 0'}
def write(text, font, x, y, k=1, gap=1, h=0):                                        # -> squares of a line, and the column after it; k = 2: every point is 2 squares wide, h: and h squares high
    S = []
    for ch in text:
        g = font[ch].split(); S += [(x + c * k + i, y + r * (h or k) + j) for r, row in enumerate(g) for c, v in enumerate(row) if v == '1' for i in range(k) for j in range(h or k)]; x += len(g[0]) * k + gap
    return S, x - gap
# 1: the name (exactly 53 columns), the role, and his cup from the rest
a, e = write('FAYAZ', BIG, 0, 0); b, f = write('NOOR', BIG, e + 2, 0); name = a + b; assert f == 53 and len(name) == 145, (f, len(name))
role = write('FULL-STACK', SMALL, 0, 10)[0] + write('AI ENGINEER', SMALL, 0, 16)[0]
CUP = '..1.... ...1... ..1.... ....... 11111.. 1...111 1...1.1 1...111 1...1.. .111... 1111111'.split()
cup = [(46 + c, 10 + r) for r, row in enumerate(CUP) for c, v in enumerate(row) if v == '1']; assert len(role) + len(cup) == 226
P1 = [(p, 'a') for p in a] + [(p, 'g') for p in b] + [(p, 'b') for p in role] + [(p, 'c') for p in cup]
# 2: the calendar block in the middle; its columns dance like the bars of an equalizer (no numbers, no months: this is music, not a statistic)
TOP = 7; BEATS = 9; ph = [(.21, 1.9, .4), (.47, -2.7, 2.1), (.93, 4.1, 1.2)]
def bar(x, b): v = sum(math.sin(x * f + b * g + h) * a for (f, g, h), a in zip(ph, (1, .8, .5))); j = random.Random(x * 97 + b * 13).random() * 2.6 - 1.3; return max(1, min(7, round(3.8 + v * 1.5 + j + (.9 if b % 2 == 0 else -.7))))
lvl = lambda x, y, b: '0' if 7 - y > bar(x, b) else '1234'[min(3, (7 - y) * 4 // 7)] if True else '0'
P2 = [((x, TOP + y), lvl(x, y, 0)) for x in range(53) for y in range(7)]
# 3: the number, PULL REQUESTS, and from the rest the sign for merged. From 1000 on the digits are half as wide.
assert len(N) < 5, 'five digits need a new drawing'
big3, end = write(N, BIG, 0, 0, 2 if len(N) < 4 else 1, 1 if len(N) < 4 else 2, 2); words = write('PULL REQUESTS', TINY, 0, 16)[0]; need = 371 - len(big3) - len(words)
GW, GH = 53 - end - 2, 14; TICK = [(.14, .47), (.42, .8), (.94, .1)]; TICK = [(x * GW, y * GH) for x, y in TICK]
def off(x, y):                                                                  # how far a square is from the line of the tick
    return min(math.dist((x, y), (p[0] + (q[0] - p[0]) * u, p[1] + (q[1] - p[1]) * u)) for p, q in zip(TICK, TICK[1:]) for u in [max(0, min(1, ((x - p[0]) * (q[0] - p[0]) + (y - p[1]) * (q[1] - p[1])) / math.dist(p, q) ** 2))])
assert 20 < need <= GW * GH, need
sign = [(end + 2 + c, r) for _, c, r in sorted((off(c + .5, r + .5), c, r) for r in range(GH) for c in range(GW))[:need]]
P3 = [(p, 'd') for p in big3] + [(p, 'e') for p in words] + [(p, 'f') for p in sign]
for P in (P1, P2, P3): assert len({p for p, _ in P}) == 371 and all(0 <= x < 53 and 0 <= y < ROWS for (x, y), _ in P)
# who flies where: all together the shortest ways, so nobody crosses without need
def match(A, B):
    d = np.array([[(p[0] - q[0]) ** 2 + 1.6 * (p[1] - q[1]) ** 2 for q, _ in B] for p, _ in A], float); d += np.random.default_rng(3).random(d.shape) * 6; return linear_sum_assignment(d)[1]
i2 = match(P1, P2); i3 = match([P2[i] for i in i2], P3)
C = {'light': dict(zip('01234', ('#ebedf0', '#9be9a8', '#40c463', '#30a14e', '#216e39')), a='#1a5c2e', g='#2a8c45', b='#2f9e4c', c='#b7791f', d='#8250df', e='#8250df', f='#1f883d', w='#eff1f4'),
     'dark': dict(zip('01234', ('#1d232b', '#0e4429', '#006d32', '#26a641', '#39d353')), a='#4be467', g='#2bb84c', b='#2bb84c', c='#d99a3c', d='#b083f0', e='#b083f0', f='#39d353', w='#161b22')}
T = 17.0; FLY = ((3.9, 6.1), (9.6, 11.8), (14.6, 16.9)); DANCE = (6.1, 9.4)                          # when they fly
at = lambda p: f'{num(X0 + p[0] * PITCH)}px,{num(Y0 + p[1] * PITCH)}px'; pc = lambda t: num(100 * t / T, 2) + '%'
for theme, c in C.items():
    css, box = [], []
    for k in range(371):
        S = [P1[k], P2[i2[k]], P3[i3[k]], P1[k]]; fr = [f'0%{{transform:translate({at(S[0][0])}) scale(1);fill:{c[S[0][1]]};animation-timing-function:linear}}']
        # a light runs over the name while it stands there
        w = .7 + (S[0][0][0] + S[0][0][1] * .8) / 53 * 1.5; fr += [f'{pc(w)}{{transform:translate({at(S[0][0])}) scale(1)}}{pc(w + .16)}{{transform:translate({at(S[0][0])}) scale(.62)}}{pc(w + .5)}{{transform:translate({at(S[0][0])}) scale(1)}}']
        x2, y2 = S[1][0][0], S[1][0][1] - TOP
        for j, (s, e) in enumerate(FLY):
            if j == 1:                                                          # the dance: colour only, the squares stay in their calendar
                for b in range(1, BEATS):
                    q0 = DANCE[0] + (b - .45) * (DANCE[1] - DANCE[0]) / BEATS; q1 = q0 + .13; u0, u1 = c[lvl(x2, y2, b - 1)], c[lvl(x2, y2, b)]
                    if u0 != u1: fr.append(f'{pc(q0)}{{transform:translate({at(S[1][0])}) scale(1);fill:{u0}}}{pc(q1)}{{transform:translate({at(S[1][0])}) scale(1);fill:{u1}}}')
                S[1] = (S[1][0], lvl(x2, y2, BEATS - 1))
            (p, u), (q, v) = S[j], S[j + 1]; far = abs(p[0] - q[0]) + abs(p[1] - q[1]); lag = (q[0] if j != 1 else p[0]) / 53 * .85 + rnd.random() * .25; d = .72 + min(.4, far * .018); t0, t1 = s + lag, min(e, s + lag + d); mid = ((p[0] + q[0]) / 2 + rnd.uniform(-.6, .6), (p[1] + q[1]) / 2 - min(2.2, far * .12)); z = 1 + min(.5, far * .03)
            fr += [f'{pc(t0)}{{transform:translate({at(p)}) scale(1);fill:{c[u]};animation-timing-function:cubic-bezier(.5,0,.8,.6)}}{pc((t0 + t1) / 2)}{{transform:translate({at(mid)}) scale({num(z, 2)});animation-timing-function:cubic-bezier(.2,.4,.4,1)}}{pc(t1)}{{transform:translate({at(q)}) scale(1);fill:{c[v]}}}']
        css.append(f'@keyframes q{k}{{{"".join(fr)}100%{{transform:translate({at(S[0][0])}) scale(1);fill:{c[S[0][1]]}}}}}'); box.append(f'<use href="#q" style="transform:translate({at(S[0][0])});fill:{c[S[0][1]]};animation-name:q{k}"/>')
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W // 2}" height="{H // 2}" role="img" aria-label="Fayaz Noor, Full-Stack AI Engineer. {N} accepted pull requests."><style>use{{animation-duration:{num(T)}s;animation-iteration-count:infinite}}{"".join(css)}@media (prefers-reduced-motion:reduce){{use{{animation:none}}}}</style><defs><rect id="q" width="{SQ}" height="{SQ}" rx="{RX}"/><pattern id="w" x="{X0}" y="{Y0}" width="{PITCH}" height="{PITCH}" patternUnits="userSpaceOnUse"><rect width="{SQ}" height="{SQ}" rx="{RX}" fill="{c['w']}"/></pattern></defs><rect x="{X0}" y="{Y0}" width="{53 * PITCH - 6}" height="{ROWS * PITCH - 6}" fill="url(#w)"/>{"".join(box)}</svg>'''
    (OUT / f'calendar-{theme}.svg').write_text(svg); print(theme, len(svg) // 1024, 'KB')
