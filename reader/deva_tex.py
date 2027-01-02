# -*- coding: utf-8 -*-
"""Devanagari for pdfLaTeX without an installed font: writes the outlines of every syllable of the text into sa-glyphs.tex.

    python deva_tex.py FONT.ttf            (in the folder with main.tex)

FONT.ttf is Shobhika of the Indian Institute of Technology Bombay (https://github.com/Sandhi-IITBombay/Shobhika, SIL Open Font
License 1.1) with TrueType outlines. The font is published with PostScript outlines (.otf); "python deva_tex.py Shobhika-Regular.otf"
turns them into TrueType outlines first. Needs the packages uharfbuzz and fonttools.

All .tex files of the folder are read. The Devanagari in them is ordinary Unicode text; devasource.sty divides the words into
syllables in the same way as syllables() here. The text of the font license at the top of an existing sa-glyphs.tex is kept.
CC0 1.0 for this program. Claude Opus 5.6, January 2027."""
import io, re, sys, zlib
from pathlib import Path
import uharfbuzz as hb
from fontTools import subset
from fontTools.ttLib import TTFont, newTable

def ranges(*a): return {chr(c) for x, y in a for c in range(x, y + 1)}
BASE = ranges((0x904, 0x939), (0x958, 0x961), (0x950, 0x950), (0x972, 0x97F)); HALT = {'\u094d'}; SINGLE = ranges((0x964, 0x96F)) | {'\u0970'}

def syllables(word):
    out, cur, open_ = [], '', False
    for c in word:
        if c in SINGLE:
            if cur: out.append(cur); cur = ''
            out.append(c); open_ = False
        elif c in BASE and not open_:
            if cur: out.append(cur)
            cur = c
        else: cur += c; open_ = c in HALT
    return out + [cur] if cur else out

def truetype(data):
    """PostScript outlines to TrueType outlines (fonttools, cu2qu), nothing else changed."""
    from fontTools.pens.cu2quPen import Cu2QuPen
    from fontTools.pens.ttGlyphPen import TTGlyphPen
    f = TTFont(io.BytesIO(data))
    if 'CFF ' not in f: return data
    gs, order, glyphs = f.getGlyphSet(), f.getGlyphOrder(), {}
    for n in order:
        pen = TTGlyphPen(gs); gs[n].draw(Cu2QuPen(pen, f['head'].unitsPerEm / 1000, reverse_direction=True)); glyphs[n] = pen.glyph()
    f['loca'] = newTable('loca'); g = f['glyf'] = newTable('glyf'); g.glyphOrder = order; g.glyphs = glyphs
    for n in order: glyphs[n].recalcBounds(g)
    f['hmtx'].metrics = {n: (w, getattr(glyphs[n], 'xMin', 0)) for n, (w, _) in f['hmtx'].metrics.items()}
    m = f['maxp']; m.tableVersion = 0x00010000
    for a, v in dict(maxZones=1, maxTwilightPoints=0, maxStorage=0, maxFunctionDefs=0, maxInstructionDefs=0, maxStackElements=0, maxSizeOfInstructions=0, maxComponentElements=0).items(): setattr(m, a, v)
    post = f['post']; post.formatType, post.extraNames, post.mapping, post.glyphOrder = 2.0, [], {}, order      # keep the names of the glyphs
    del f['CFF ']
    if 'VORG' in f: del f['VORG']
    f.sfntVersion = '\x00\x01\x00\x00'; b = io.BytesIO(); f.save(b); return b.getvalue()

def main(font, folder='.'):
    folder = Path(folder); out = folder / 'sa-glyphs.tex'; data = truetype(Path(font).read_bytes())
    text = '\n'.join(re.sub(r'(?m)(?<!\\)%.*', '', f.read_text(encoding='utf-8')) for f in sorted(folder.glob('*.tex')) if f != out)
    words = set(re.findall('[\u0900-\u097F]+', text)); syl = sorted({s for w in words for s in syllables(w)})
    hf = hb.Font(hb.Face(data)); k = 1000 / hf.face.upem; shaped, gids, uni, none = {}, set(), {}, []
    for w in syl:
        b = hb.Buffer(); b.add_str(w); b.guess_segment_properties(); b.script, b.language, b.direction = 'deva', 'sa', 'ltr'; hb.shape(hf, b, {'kern': True, 'liga': True})
        q = list(zip(b.glyph_infos, b.glyph_positions)); cl = sorted({i.cluster for i, _ in q}) + [len(w)]; x, run, seen = 0, [], set()
        for i, p in q:
            g = i.codepoint; run.append((g, x + p.x_offset, p.y_offset)); x += p.x_advance; gids.add(g); none += [w] * (g == 0)
            if i.cluster not in seen and g not in uni: uni[g] = w[i.cluster:cl[cl.index(i.cluster) + 1]]
            seen.add(i.cluster)
        shaped[w] = (x, run)
    f = TTFont(io.BytesIO(data)); order = f.getGlyphOrder(); name = lambda n: (f['name'].getDebugName(n) or '').replace('\n', ' '); ps, version, notice, licence = name(6), name(5), name(0), name(13)
    os2, head = f['OS/2'], f['head']; adv = {g: f['hmtx'][order[g]][0] for g in gids}
    o = subset.Options(); o.layout_features, o.name_IDs, o.notdef_outline, o.hinting, o.glyph_names = [], [], True, False, True; o.drop_tables += ['GSUB', 'GPOS', 'GDEF']
    s = subset.Subsetter(o); s.populate(glyphs={order[g] for g in gids}); s.subset(f); b = io.BytesIO(); f.save(b); t = TTFont(io.BytesIO(b.getvalue())); new = {n: i for i, n in enumerate(t.getGlyphOrder())}
    for tag in list(t.keys()):
        if tag not in ('GlyphOrder', 'head', 'hhea', 'maxp', 'hmtx', 'loca', 'glyf', 'cvt ', 'fpgm', 'prep'): del t[tag]
    b = io.BytesIO(); t.save(b); small = b.getvalue(); m = {g: new[order[g]] for g in gids}; q = lambda v: '%.0f' % (v * k)
    crc = zlib.crc32(''.join(syl).encode()); tag = ''.join(chr(65 + (crc >> (5 * i)) % 26) for i in range(6)) + '+' + ps; it = sorted((m[g], u) for g, u in uni.items())
    maps = ['%d beginbfchar\n' % len(it[i:i + 100]) + '\n'.join('<%04X> <%s>' % (c, u.encode('utf-16-be').hex().upper()) for c, u in it[i:i + 100]) + '\nendbfchar' for i in range(0, len(it), 100)]
    tou = '/CIDInit /ProcSet findresource begin 12 dict begin begincmap /CIDSystemInfo << /Registry (Adobe) /Ordering (UCS) /Supplement 0 >> def /CMapName /Adobe-Identity-UCS def /CMapType 2 def 1 begincodespacerange <0000> <FFFF> endcodespacerange\n' + '\n'.join(maps) + '\nendcmap CMapName currentdict /CMap defineresource pop end end'
    top = ''
    if out.exists():
        old = out.read_text(encoding='utf-8'); end = '% ==== End of the licence of the font data ===='
        if end in old: top = old[:old.index(end) + len(end)] + '\n'
    L = ['%% The Devanagari syllables of this text, shaped with HarfBuzz, with the outlines of their letter forms.', '%% Outlines from %s, %s.' % (ps, version), '%% %s' % notice, '%% Licence: %s' % licence, '%% %d syllables. On the page they are ordinary Unicode text.' % len(syl),
         r'\GlyphSourceBegin{SA}{0}{%s}{%s %s %s %s}{%s}{%s}{%s}' % (tag, q(head.xMin), q(head.yMin), q(head.xMax), q(head.yMax), q(os2.sTypoAscender), q(os2.sTypoDescender), ' '.join('%d [%s]' % (m[g], q(adv[g])) for g in sorted(gids, key=lambda g: m[g])))]
    h = zlib.compress(small, 9).hex().upper(); L += [r'\GlyphSourceData{%s}' % h[i:i + 20000] for i in range(0, len(h), 20000)] + [r'\GlyphSourceMap{%s}' % tou, r'\GlyphSourceEndTrueType{%d}' % len(small)]
    for w in syl:
        width, run = shaped[w]
        if all(y == 0 for _, _, y in run):
            a, hx, x = '[', '', 0
            for g, gx, _ in run:
                if abs((gx - x) * k) >= 1: a += ('<%s>' % hx if hx else '') + q(x - gx) + ' '; hx = ''
                hx += '%04X' % m[g]; x = gx + adv[g]
            ops = a + '<%s>]TJ' % hx
        else: ops = ' '.join('1 0 0 1 %s %s Tm<%04X>Tj' % (q(gx), q(y), m[g]) for g, gx, y in run)
        L.append(r'\GA{%s}{%s}{%s}{%s}' % (''.join('%04X' % ord(c) for c in w), q(width), w.encode('utf-16-be').hex().upper(), ops))
    chars = sorted({c for w in words for c in w}); L.append(''.join(r'\Dv%s{%04X}' % ('B' if c in BASE else 'H' if c in HALT else 'S' if c in SINGLE else 'M', ord(c)) for c in chars)); L.append(r'\endinput')
    out.write_bytes((top + '\n'.join(L) + '\n').encode('utf-8')); print('words', len(words), 'syllables', len(syl), 'without a glyph', none[:8], '' if top else '| ADD THE TEXT OF THE FONT LICENSE AT THE TOP OF sa-glyphs.tex')

if __name__ == '__main__': main(*sys.argv[1:3])
