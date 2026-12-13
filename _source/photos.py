"""Makes the pictures that are new in version 10: RISPL's own wood photos and cut-out portraits. Run once: python photos.py"""
import pathlib
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps

ROOT = pathlib.Path(__file__).resolve().parents[3]
IMG = pathlib.Path(__file__).resolve().parents[1] / 'shared/img'
FILM = ROOT / 'RISPL-MEDIA/04-harvest-film-and-media-review/harvesting-video/stills'
MAN = ROOT / 'RISPL-MEDIA/02-sorted-archive/usable-after-permission/B-support/hero/P0264__IMG_20251125_142250.jpg'
PHOTOS = {  # name: (file, crop as fractions left top right bottom, widths)
    'wood-heart': (FILM / 'rispl-harvest-0151.5.jpg', (.14, 0, .84, 1), (640, 1200)),
    'wood-bark': (FILM / 'rispl-harvest-0117.3.jpg', (0, 0, 1, 1), (800, 1600)),
    'wood-logs': (FILM / 'rispl-harvest-0210.5.jpg', (0, 0, 1, .8), (800, 1600)),
    'owner-land': (MAN, (0, .3, 1, 1), (640, 1200)),
}


def save_photos():
    for name, (file, (l, t, r, b), widths) in PHOTOS.items():
        m = ImageOps.exif_transpose(Image.open(file)).convert('RGB')
        m = m.crop((int(l * m.width), int(t * m.height), int(r * m.width), int(b * m.height)))
        for w in widths:
            w = min(w, m.width)
            out = m.resize((w, round(m.height * w / m.width)), Image.LANCZOS)
            out.save(IMG / f'{name}-{w}.webp', quality=78, method=6)
            print(name, out.size)


def cut_out(name):
    """The portraits came on white. Anything near-white that reaches the edge of the picture becomes see-through."""
    m = Image.open(IMG / f'p-{name}-640.webp').convert('RGB')
    m = m.crop((8, 8, m.width - 8, m.height - 8))  # a faint printed edge runs round the picture
    w, h = m.size
    a = np.asarray(m).astype(int)
    paper = np.median(a[:40].reshape(-1, 3), axis=0)
    white = np.abs(a - paper).max(axis=2) < 14
    flood = Image.fromarray(np.where(white, 255, 0).astype('uint8'))
    ring = Image.new('L', (w + 2, h + 1), 255)
    ring.paste(flood, (1, 1))
    ImageDraw.floodfill(ring, (0, 0), 128)
    back = np.asarray(ring.crop((1, 1, w + 1, h + 1))) == 128
    tight = Image.fromarray(np.where(back, 0, 255).astype('uint8')).filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.MinFilter(5))
    alpha = tight.filter(ImageFilter.GaussianBlur(1))
    # spread the colours of the person outward, so no pale line shows round the soft edge
    solid = np.asarray(tight.filter(ImageFilter.MinFilter(3))) > 250
    rgb, known = a.astype(float) * solid[..., None], solid.astype(float)
    for _ in range(7):
        blur = lambda x: sum(np.roll(x, d, (0, 1)) for d in ((0, 0), (0, 1), (0, -1), (1, 0), (-1, 0)))
        num, den = blur(rgb * known[..., None]), blur(known)
        fill = (known == 0) & (den > 0)
        rgb[fill], known[fill] = num[fill] / den[fill][:, None], 1
    out = Image.fromarray(np.dstack([rgb, np.asarray(alpha)]).clip(0, 255).astype('uint8'), 'RGBA')
    out.save(IMG / f'cut-{name}-624.webp', quality=88, method=6)
    print(name, out.size, paper)


if __name__ == '__main__':
    save_photos()
    for who in ('chandrashekar', 'ravikumar', 'shetty', 'ramaiah'):
        cut_out(who)
