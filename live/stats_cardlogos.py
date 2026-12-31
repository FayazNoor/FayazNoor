# Stats I, the player card with a small logo beside every language and tool. The card itself is in stats_card.py, the logos are from simple-icons (CC0).
from art import *
import stats_card
ICON = json.loads((pathlib.Path(__file__).resolve().parent / 'icons.json').read_text())
ICON.update({'Matplotlib': ['#11557c', None], 'Seaborn': ['#444876', None], 'XGBoost': ['#189fdd', None], 'SQL': ['#0b7285', 'M12 1.5C6.8 1.5 3 3.2 3 5.5v13c0 2.3 3.8 4 9 4s9-1.700 9-4v-13c0-2.300-3.800-4-9-4zm0 2c4.300 0 7 1.300 7 2s-2.700 2-7 2-7-1.300-7-2 2.700-2 7-2zM5 8.300c1.700.8 4.200 1.200 7 1.200s5.300-.4 7-1.200v3.200c0 .7-2.700 2-7 2s-7-1.300-7-2zm0 6c1.700.8 4.200 1.200 7 1.200s5.300-.4 7-1.200v4.200c0 .7-2.700 2-7 2s-7-1.300-7-2z']})
def lum(h): r, g, b = (int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)); return .2126 * r ** 2.2 + .7152 * g ** 2.2 + .0722 * b ** 2.2
def logo(a, name, x, y, z):                                 # a rounded tile in the colour of the logo; gives back the colour for the bar
    col, d = ICON.get(name, ['#5b6572', None]); bar = col
    if a.theme == 'dark' and lum(col) < .03: col = bar = '#39424e'     # nearly black logos need a ground that can be seen
    ink = '#14171b' if lum(col) > .36 else '#ffffff'
    if name == 'Python': col, ink, bar = '#306998', '#ffd43b', '#ffd43b' if a.theme == 'dark' else '#e8b100'
    if name == 'Rust': bar = '#ce422b'
    a.r(x, y, z, z, col, z * .24); k = z * .6
    if d: a.raw(f'<path d="{d}" fill="{ink}" transform="translate({num(x + (z - k) / 2)} {num(y + (z - k) / 2)}) scale({num(k / 24, 3)})"/>')
    else: a.t(name[0].upper(), z * .56, x + z / 2, y + z * .7, 'black', ink, 'middle')
    return bar
def draw(c, theme, phone): return stats_card.draw(c, theme, phone, logo)
if __name__ == '__main__': main('cardlogos', draw)
