# Text as shapes: GitHub shows an SVG as a picture and loads no fonts, so every word is drawn as an outline.
# from letters import Font; f = Font('Archivo', wght=800, wdth=100); d = f.path('Fayaz Noor', 120, x=40, y=200); w = f.width('Fayaz Noor', 120)
import pathlib, uharfbuzz as hb
HERE = pathlib.Path(__file__).resolve().parent
def num(v, p=1):
    s = f'{v:.{p}f}'; s = s.rstrip('0').rstrip('.') if '.' in s else s
    return '0' if s in ('-0', '') else s
class Pen:                                                  # collects one glyph as an SVG path, moved and scaled
    def __init__(s, k, x, y, p): s.k, s.x, s.y, s.p, s.o = k, x, y, p, []
    def q(s, *P): return ' '.join(num(s.x + a * s.k, s.p) + ',' + num(s.y - b * s.k, s.p) for a, b in P)
    def moveTo(s, a): s.o.append('M' + s.q(a))
    def lineTo(s, a): s.o.append('L' + s.q(a))
    def qCurveTo(s, *a): s.o.append('Q' + s.q(*a))
    def curveTo(s, *a): s.o.append('C' + s.q(*a))
    def closePath(s): s.o.append('Z')
    def endPath(s): pass
class Font:
    def __init__(s, name, **axes):
        s.face = hb.Face(hb.Blob.from_file_path(str(HERE / 'fonts' / f'{name}.ttf'))); s.font = hb.Font(s.face); s.em = s.face.upem
        if axes: s.font.set_variations(axes)
    def shape(s, text, features=None):
        b = hb.Buffer(); b.add_str(text); b.guess_segment_properties(); hb.shape(s.font, b, features or {'kern': True, 'liga': False}); return list(zip(b.glyph_infos, b.glyph_positions))
    def width(s, text, size, track=0, features=None):       # track: extra space between letters, in em
        g = s.shape(text, features); return sum(p.x_advance for _, p in g) * size / s.em + track * size * max(0, len(g) - 1)
    def glyphs(s, text, size, x=0, y=0, track=0, anchor='start', p=1, features=None):    # one path per glyph: [(path, x, advance)]
        k = size / s.em; x -= s.width(text, size, track, features) * {'start': 0, 'middle': .5, 'end': 1}[anchor]; out = []
        for i, q in s.shape(text, features):
            n = Pen(k, x + q.x_offset * k, y - q.y_offset * k, p); s.font.draw_glyph_with_pen(i.codepoint, n); a = q.x_advance * k + track * size; out.append((''.join(n.o), x, a)); x += a
        return out
    def path(s, *a, **k): return ''.join(g[0] for g in s.glyphs(*a, **k))
