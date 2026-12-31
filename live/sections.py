# The quiet part of the page: headings, one row for every piece of work, and the buttons. The same letters and colours as the big pictures; the words are here, not in the README.
# python sections.py <folder>
import pathlib, sys
from art import *
HEADS = {'work': 'Work', 'stats': 'Stats', 'fun': 'For fun', 'hello': 'Say hello'}
ROWS = {'clients': ('Four client products', 'Monitoring for phone lines, websites and email, contracts and invoices, answers from company data, and AI agents for office work. Built at TensorFold.'),
        'plugin': ('Google Workspace plugin', 'Lets OpenClaw agents work with Google Workspace: 24 tools for 6 services, open to everyone.'),
        'source': ('Open source', 'Accepted pull requests in pointblank, great-tables, MTEB, MockK, LightRAG and more. I work with an AI assistant and review every change myself.'),
        'islah': ('Islah', 'An investing app for shareholders on the Pakistan Stock Exchange. I am the founder and lead developer.'),
        'campus': ('Islamia College in 3D', 'Walk through a century-old campus in the browser.'),
        'dastarkhwan': ('DastarKhwan', 'A dinner-table game for many players, made alone in 90 minutes.')}
BUTTONS = {'portfolio': 'Portfolio', 'cv': 'CV', 'linkedin': 'LinkedIn', 'kaggle': 'Kaggle', 'email': 'Email'}
def wrap(s, z, w):
    out = ['']
    for q in s.split():
        if FONTS['body'].width((out[-1] + ' ' + q).strip(), z) <= w: out[-1] = (out[-1] + ' ' + q).strip()
        else: out.append(q)
    return out
if __name__ == '__main__':
    out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
    for theme in THEMES:
        for k, t in HEADS.items():
            z = 34; a = Art(round(black(100).width(t, z)) + 6, theme); a.t(t, z, 0, 28, 'black'); (out / f'head-{k}-{theme}.svg').write_text(a.svg(38, t))
        for k, (t, text) in ROWS.items():
            for phone in (False, True):
                a = Art(400 if phone else 846, theme); f = black(100); a_h = 0
                if phone: L = wrap(text, 16.5, 356); h = 60 + len(L) * 23 + 8; a.r(0, 0, 400, h, 'panel', 8); a.t(t, 24, 22, 40, f); [a.t(l, 16.5, 22, 68 + i * 23, 'body', 'soft') for i, l in enumerate(L)]
                else: L = wrap(text, 15.5, 500); h = max(64, 38 + len(L) * 22); y = h / 2 - (len(L) - 1) * 11 + 5.4; a.r(0, 0, 846, h, 'panel', 8); a.t(t, 21, 22, h / 2 + 7.4, f); [a.t(l, 15.5, 324, y + i * 22, 'body', 'soft') for i, l in enumerate(L)]
                (out / f'row-{k}-{"phone-" if phone else ""}{theme}.svg').write_text(a.svg(h + 6, f'{t}. {text}'))      # 6: the gap to the next row
        for k, t in BUTTONS.items():
            w = round(FONTS['bold'].width(t, 16)) + 36; a = Art(w, theme); a.r(0, 0, w, 42, 'ink', 8); a.t(t, 16, 18, 26.6, 'bold', 'on'); (out / f'button-{k}-{theme}.svg').write_text(a.svg(42, t))
    print(len(list(out.glob('*.svg'))), 'pictures', sum(f.stat().st_size for f in out.glob('*.svg')) // 1024, 'KB')
