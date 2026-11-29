"""Builds every animated SVG used by the README into ../../assets.

Run:  python tools/readme-art/build.py
Needs: pip install fonttools uharfbuzz
Game numbers (resistances, HP, waves) are parsed from game-parts/, so the art can never drift from the game.
"""
import os, sys, runpy, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
os.chdir(HERE)
from paths import FONT_DIR, OUT

FONTS = {
    'tiro.ttf': 'tirodevanagarihindi/TiroDevanagariHindi-Regular.ttf',
    'cinzdec.ttf': 'cinzeldecorative/CinzelDecorative-Bold.ttf',
    'cinzel.ttf': 'cinzel/Cinzel%5Bwght%5D.ttf',
}
BASE = 'https://raw.githubusercontent.com/google/fonts/main/ofl/'

os.makedirs(FONT_DIR, exist_ok=True)
os.makedirs(OUT, exist_ok=True)
for name, path in FONTS.items():
    dest = os.path.join(FONT_DIR, name)
    if not os.path.exists(dest):
        print('fetching', name)
        urllib.request.urlretrieve(BASE + path, dest)

runpy.run_path(os.path.join(HERE, 'banner.py'))
import panels1, panels2, panels3
panels1.tagline(); panels1.divider(); panels1.footer(); panels1.astras()
panels2.matrix(); panels2.waves()
panels3.controls()
for f in sorted(os.listdir(OUT)):
    print(f'{f:14s} {os.path.getsize(os.path.join(OUT, f)):>8,} bytes')
