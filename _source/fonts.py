"""Makes the small Kannada and Hindi fonts the site uses, from the full ones in ../font-test/fonts. Run once."""
import pathlib
from fontTools import subset, ttLib
from fontTools.varLib import instancer
HERE = pathlib.Path(__file__).resolve().parent
JOBS = {'anek-kannada': ('anek-kannada-kannada', [(0x0C80, 0x0CFF), (0x200C, 0x200D)]), 'anek-devanagari': ('anek-devanagari-devanagari', [(0x0900, 0x097F), (0x200C, 0x200D), (0x25CC, 0x25CC)])}
for out, (src, ranges) in JOBS.items():
    f = ttLib.TTFont(HERE / f'../font-test/fonts/{src}.woff2')
    print(out, {a.axisTag: (a.minValue, a.defaultValue, a.maxValue) for a in f['fvar'].axes})
    f = instancer.instantiateVariableFont(f, {'wdth': 100, 'wght': (300, 400, 700)})
    for g in f.getGlyphOrder():
        f['gvar'].variations.setdefault(g, [])
    o = subset.Options()
    o.flavor, o.hinting, o.desubroutinize = 'woff2', False, True
    s = subset.Subsetter(o)
    s.populate(unicodes=[c for a, b in ranges for c in range(a, b + 1)])
    s.subset(f)
    f.flavor = 'woff2'
    p = HERE / f'../shared/fonts/{out}.woff2'
    f.save(p)
    print(p.stat().st_size, len(f.getGlyphOrder()))
