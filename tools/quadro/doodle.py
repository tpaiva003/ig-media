import random, math
R=random.Random(7)
def j(v,a=1.0): return v+R.uniform(-a,a)
def circle(cx,cy,r,n=18):
    pts=[]
    for i in range(n+2):
        a=2*math.pi*i/n - 0.3
        rr=r*(1+R.uniform(-0.015,0.015)); pts.append((cx+rr*math.cos(a), cy+rr*math.sin(a)))
    d=f"M{pts[0][0]:.1f} {pts[0][1]:.1f} "
    for i in range(1,len(pts)-1):
        mx=(pts[i][0]+pts[i+1][0])/2; my=(pts[i][1]+pts[i+1][1])/2
        d+=f"Q{pts[i][0]:.1f} {pts[i][1]:.1f} {mx:.1f} {my:.1f} "
    return d
def line(pts):
    d=f"M{j(pts[0][0]):.1f} {j(pts[0][1]):.1f} "
    for i in range(1,len(pts)):
        x0,y0=pts[i-1]; x1,y1=pts[i]; mx=(x0+x1)/2+R.uniform(-1.2,1.2); my=(y0+y1)/2+R.uniform(-1.2,1.2)
        d+=f"Q{mx:.1f} {my:.1f} {j(x1):.1f} {j(y1):.1f} "
    return d
HAIR={
 'a': lambda x,y,s: line([(x-42*s,y-10*s),(x-38*s,y-46*s),(x,y-60*s),(x+38*s,y-46*s),(x+44*s,y-8*s)]),
 'b': lambda x,y,s: line([(x-48*s,y+40*s),(x-50*s,y-30*s),(x,y-62*s),(x+50*s,y-30*s),(x+48*s,y+40*s)]),
 'c': lambda x,y,s: line([(x-40*s,y-24*s),(x-30*s,y-56*s),(x-14*s,y-36*s),(x,y-62*s),(x+14*s,y-38*s),(x+30*s,y-58*s),(x+40*s,y-24*s)]),
 'd': lambda x,y,s: line([(x-44*s,y-16*s),(x-30*s,y-54*s),(x+20*s,y-60*s),(x+44*s,y-20*s)])+line([(x-30*s,y-54*s),(x-6*s,y-36*s),(x+20*s,y-60*s)]),
 'e': lambda x,y,s: line([(x-46*s,y+30*s),(x-48*s,y-36*s),(x-10*s,y-62*s),(x+40*s,y-48*s),(x+48*s,y+30*s)])+line([(x-10*s,y-62*s),(x+10*s,y-30*s),(x+40*s,y-48*s)]),
 'f': lambda x,y,s: line([(x-40*s,y-30*s),(x-10*s,y-58*s),(x+30*s,y-54*s),(x+44*s,y-28*s)]),
}
def person(x,y,s=1.0,hair='a',mood='happy',shirt='#3FA7E0',arm='down'):
    """Returns list of (path_d, fill) elements, drawn in order. (x,y)=face centre."""
    els=[]
    els.append((circle(x,y,44*s),None))
    els.append((HAIR[hair](x,y,s),None))
    els.append((line([(x-16*s,y-4*s),(x-15*s,y+2*s)]),None)); els.append((line([(x+16*s,y-4*s),(x+15*s,y+2*s)]),None))
    if mood=='happy': els.append((line([(x-16*s,y+16*s),(x,y+26*s),(x+16*s,y+16*s)]),None))
    elif mood=='sad': els.append((line([(x-16*s,y+26*s),(x,y+16*s),(x+16*s,y+26*s)]),None))
    else: els.append((line([(x-14*s,y+20*s),(x+14*s,y+20*s)]),None))
    # body (shirt) closed shape
    bx=x; by=y+50*s
    body=f"M{bx-26*s:.1f} {by:.1f} Q{bx-70*s:.1f} {by+10*s:.1f} {bx-72*s:.1f} {by+70*s:.1f} L{bx-66*s:.1f} {by+170*s:.1f} L{bx+66*s:.1f} {by+170*s:.1f} L{bx+72*s:.1f} {by+70*s:.1f} Q{bx+70*s:.1f} {by+10*s:.1f} {bx+26*s:.1f} {by:.1f} Q{bx:.1f} {by+18*s:.1f} {bx-26*s:.1f} {by:.1f} Z"
    els.append((body,shirt))
    if arm=='up':
        els.append((line([(x+66*s,y+90*s),(x+110*s,y+30*s),(x+118*s,y-40*s)]),None))
    elif arm=='scratch':
        els.append((line([(x-66*s,y+90*s),(x-90*s,y+30*s),(x-56*s,y-20*s)]),None))
    return els
