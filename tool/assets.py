"""Lays the site's pictures in from the app's repository: the paper's tooth, the oak, the
app's icon, the hand-drawn icons as one sprite, and the store's screenshots, small.

`python3 tool/assets.py icons` lays in only the icons' sprite.
`python3 tool/assets.py news` lays in only What's New's pictures: the pieces of the app's screen
`tool/shots/site_news_test.dart` cuts out (build/site_news/{en,ru}), as img/news/{lang}-{v}-{name}.webp
for the version they show. NEWS=<folder> reads them from elsewhere — a worktree of the app's.
`python3 tool/assets.py news 1.0.12` lays in that version's alone.
"""
import os, re, sys
from pathlib import Path
from PIL import Image

APP = Path.home() / 'Development/polk'
IMG = Path(__file__).resolve().parent.parent / 'img'
NEWS = Path(os.environ.get('NEWS', APP / 'build/site_news'))

def webp(src, dst, width=None, quality=82):
    im = Image.open(src)
    if width and im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    im.save(IMG / dst, 'WEBP', quality=quality, method=6)

def news(only=None):
    """Every picture a change in releases.py names, in both languages, 900 wide: twice the
    widest it is shown at on a wide page, near three times on a phone's."""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from releases import RELEASES
    (IMG / 'news').mkdir(exist_ok=True)
    count = 0
    for r in RELEASES:
        if only and r['v'] != only:
            continue
        for change in r['changes']:
            if len(change) < 5:
                continue
            for name, _ in change[4]['shots']:
                for lang in ['en', 'ru']:
                    webp(NEWS / lang / f'{name}.png', f'news/{lang}-{r["v"]}-{name}.webp', 900, 85)
                    count += 1
    print('ok', count, 'pictures')

if sys.argv[1:2] == ['news']:
    news(*sys.argv[2:3])
    sys.exit()

# `python3 tool/assets.py icons` lays in only the icons' sprite.
if sys.argv[1:] != ['icons']:
    webp(APP / 'assets/textures/paper_light.png', 'grain.webp', 384, 70)
    webp(APP / 'assets/textures/paper_dark.png', 'grain-dark.webp', 384, 70)
    webp(APP / 'assets/textures/oak.jpg', 'oak.webp', 1400, 78)
    icon = Image.open(APP / 'tool/app_icon/notebook.png').convert('RGB')
    icon.resize((512, 512), Image.LANCZOS).save(IMG / 'icon.png', optimize=True)
    icon.resize((180, 180), Image.LANCZOS).save(IMG / 'apple-touch-icon.png', optimize=True)
    icon.resize((64, 64), Image.LANCZOS).save(IMG / 'favicon.png', optimize=True)
    for lang in ['en', 'ru']:
        for i in range(1, 9):
            webp(APP / f'build/store/{lang}/iphone_{i}.jpg', f'{lang}-iphone-{i}.webp', 760, 90)
        for i in range(1, 7):
            webp(APP / f'build/store/{lang}/mac_{i}.jpg', f'{lang}-mac-{i}.webp', 2240, 90)

# The icons, inked in the page's own colour.
names = ['export', 'favoriteFilled', 'today', 'list', 'archive', 'check', 'flagFilled',
         'reminderFilled', 'tag', 'paperLines', 'darkThemeFilled', 'project', 'notebook',
         'search', 'knight', 'more', 'lock', 'backup', 'success', 'add', 'voice', 'magic', 'time',
         'cardFile', 'note', 'repeat', 'tomato', 'paperDots', 'pro', 'progress', 'sliders',
         'reminder', 'lightTheme', 'love', 'eraser', 'week', 'daysThree', 'move', 'drag', 'keypad', 'eye', 'share']
# An icon the app has since dropped or renamed keeps the symbol the sprite already has.
kept = dict(re.findall(r'(<symbol id="([^"]+)".*?</symbol>)', (IMG / 'icons.svg').read_text(), re.S))
kept = {name: symbol for symbol, name in kept.items()}
symbols = []
for n in names:
    if not (APP / f'assets/icons/{n}.svg').exists():
        symbols.append(kept[n])
        continue
    svg = (APP / f'assets/icons/{n}.svg').read_text()
    box = re.search(r'viewBox="([^"]+)"', svg).group(1)
    body = re.sub(r'^.*?<svg[^>]*>|</svg>\s*$', '', svg, flags=re.S)
    body = re.sub(r'<title>.*?</title>', '', body, flags=re.S)
    body = body.replace('#000000', 'currentColor')
    filled = 'fill="currentColor"' if 'Filled' in n else 'fill="none"'
    symbols.append(f'<symbol id="{n}" viewBox="{box}" {filled} stroke="currentColor" '
                   f'stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">{body}</symbol>')
(IMG / 'icons.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg">' + ''.join(symbols) + '</svg>')
if sys.argv[1:] == ['icons']:
    sys.exit()
news()
print('ok', len(list(IMG.iterdir())), 'files')
