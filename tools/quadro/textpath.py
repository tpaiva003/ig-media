from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
_F={}
def font(w):
    if w not in _F: _F[w]=TTFont(f'/home/claude/wb/fontsource-kalam-5.3.1/files/kalam-latin-{w}-normal.woff')
    return _F[w]
def glyphs(text,x,y,size,anchor='start',weight=700):
    f=font(weight); gs=f.getGlyphSet(); cmap=f.getBestCmap(); upm=f['head'].unitsPerEm; s=size/upm; hm=f['hmtx']
    names=[cmap.get(ord(c),'.notdef') for c in text]
    width=sum(hm[n][0] for n in names)*s
    x0=x-width if anchor=='end' else x-width/2 if anchor=='middle' else x
    out=[]; cx=x0
    for n in names:
        pen=SVGPathPen(gs); tp=TransformPen(pen,(s,0,0,-s,cx,y)); gs[n].draw(tp)
        d=pen.getCommands()
        if d: out.append(d)
        cx+=hm[n][0]*s
    return out,width
