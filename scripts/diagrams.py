"""Draws article diagrams as SVG in the blog's colours and fonts, and renders them with headless Chrome.

An article's script builds each diagram from the helpers below and calls render() once per diagram and language.
English diagrams are saved as PNG with a pixelated placeholder. Other languages are saved as lossless WebP under the same name, so clickable-image finds the English placeholder for them too.

Needs ImageMagick (`convert`) and a headless Chrome: set CHROME to its path, or install Playwright's chromium-headless-shell.
"""

import base64
import glob
import os
import subprocess
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATIC = os.path.join(ROOT, 'static')

BG = '#1d1d1d'
PANEL = '#262626'
LINE = '#616161'
TEXT = '#F5F5F5'
MUTED = '#BDBDBD'
PINK = '#be58bd'
MAGENTA = '#B62C6D'
DARK_MAGENTA = '#602658'
SAFE = '#424242'

# Labels are written in English and translated through this table when render() draws another language
_translation = {}


def _base64(path):
    with open(os.path.join(STATIC, path), 'rb') as f:
        return base64.b64encode(f.read()).decode()


STYLE = f"""
@font-face {{ font-family: 'Sansation'; font-weight: normal; src: url(data:font/woff2;base64,{_base64('fonts/Sansation.woff2')}) format('woff2'); }}
@font-face {{ font-family: 'Sansation'; font-weight: bold; src: url(data:font/woff2;base64,{_base64('fonts/Sansation-Bold.woff2')}) format('woff2'); }}
html, body {{ margin: 0; background: {BG}; }}
svg {{ display: block; font-family: 'Sansation', sans-serif; }}
"""

DEFS = f"""
<defs>
  <marker id="head" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="{MUTED}"/></marker>
  <marker id="tail" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="{MUTED}"/></marker>
</defs>
"""

ICON = _base64('android-chrome-512x512.png')

# Same watermark as the photos of the timing belt article, in a strip added under the diagram
WATERMARK_STRIP = 50


def rect(x, y, w, h, fill=PANEL, stroke=LINE, rx=12, dash=False, width=2):
    d = ' stroke-dasharray="10 8"' if dash else ''
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"{d}/>'


def text(x, y, s, size=22, fill=TEXT, anchor='middle', bold=False):
    s = _translation.get(s, s)
    weight = ' font-weight="bold"' if bold else ''
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}"{weight}>{s}</text>'


def arrow(x1, y1, x2, y2, color=MUTED, both=False):
    start = ' marker-start="url(#tail)"' if both else ''
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="3"{start} marker-end="url(#head)"/>'


def path_arrow(points, color=MUTED):
    d = 'M ' + ' L '.join(f'{x} {y}' for x, y in points)
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="3" marker-end="url(#head)"/>'


def _watermark(w, h):
    icon = 46
    x = w - 16 - icon
    y = h - 4 - icon
    label = f'<text x="{x - 8}" y="{y + 30}" font-size="19" font-weight="bold" fill="#fff" stroke="#4a011e" stroke-width="4" stroke-linejoin="round" paint-order="stroke" text-anchor="end">MrBidouille.ch</text>'
    return f'{label}<image x="{x}" y="{y}" width="{icon}" height="{icon}" href="data:image/png;base64,{ICON}"/>'


def _chrome():
    if os.environ.get('CHROME'):
        return os.environ['CHROME']
    found = sorted(glob.glob(os.path.expanduser('~/.cache/ms-playwright/chromium_headless_shell-*/chrome-headless-shell-linux64/chrome-headless-shell')))
    if not found:
        raise SystemExit('No headless Chrome found: set CHROME to its path')
    return found[-1]


def set_language(translation):
    """Translates every label drawn from now on through this table; an empty table draws English."""
    global _translation
    _translation = translation


def render(folder, name, w, h, body, lang='en'):
    """Renders one diagram of w by h units at twice that size into static/images/articles/<folder>/."""
    h += WATERMARK_STRIP
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{DEFS}{body}{_watermark(w, h)}</svg>'
    out = os.path.join(STATIC, 'images', 'articles', folder)
    os.makedirs(os.path.join(out, 'placeholder'), exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        page = os.path.join(tmp, 'diagram.html')
        shot = os.path.join(tmp, 'diagram.png')
        with open(page, 'w') as f:
            f.write(f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{STYLE}</style></head><body>{svg}</body></html>')
        subprocess.run(
            [_chrome(), '--headless', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=2', f'--window-size={w},{h}', '--virtual-time-budget=3000', f'--screenshot={shot}', f'file://{page}'],
            check=True, capture_output=True, timeout=60,
        )
        if lang == 'en':
            target = os.path.join(out, name + '.png')
            subprocess.run(['convert', shot, target], check=True)
            subprocess.run(['convert', target, '-scale', '8x', '-sample', f'{w * 2}x{h * 2}!', os.path.join(out, 'placeholder', name + '.png')], check=True)
        else:
            target = os.path.join(out, name + '.webp')
            subprocess.run(['convert', shot, '-define', 'webp:lossless=true', target], check=True)
    print(target)
