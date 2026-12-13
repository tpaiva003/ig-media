import json, math
from doodle import person, line, circle
from textpath import glyphs
class Story:
    def __init__(s, ink="#1C1C1C", note="Exemplo ilustrativo."):
        s.ink=ink; s.sc=[]; s.note=note; s.e=None
    def scene(s, hold=0.9, speed=2.6):
        s.e=[]; s.sc.append(dict(els=s.e,hold=hold,speed=speed)); return s
    def T(s,x,y,text,size=78,color=None,anchor="start",w=700):
        g,_=glyphs(text,x,y,size,anchor,700 if w>=600 else 400); s.e.append(dict(k="glyphs",g=g,c=color or s.ink)); return s
    def P(s,d,fill=None,stroke=None,w=3.5): s.e.append(dict(k="path",d=d,f=fill,c=stroke or s.ink,w=w)); return s
    def L(s,pts,fill=None,stroke=None,w=3.5): return s.P(line(pts),fill,stroke,w)
    def rect(s,x,y,w,h,fill=None,stroke=None,sw=3.5): return s.L([(x,y),(x+w,y),(x+w,y+h),(x,y+h),(x,y)],fill,stroke,sw)
    def circ(s,x,y,r,fill=None,stroke=None,sw=3.5): return s.P(circle(x,y,r),fill,stroke,sw)
    def arrow(s,x0,y0,x1,y1,stroke=None):
        s.L([(x0,y0),(x1,y1)],None,stroke); a=math.atan2(y1-y0,x1-x0)
        p=lambda da:(x1-28*math.cos(a+da),y1-28*math.sin(a+da))
        return s.L([p(0.45),(x1,y1),p(-0.45)],None,stroke)
    def envelope(s,x,y,w=160,h=104,fill="#FFFFFF"):
        s.rect(x,y,w,h,fill); return s.L([(x,y),(x+w/2,y+h*0.55),(x+w,y)])
    def person(s,x,y,sc=0.95,hair='a',mood='happy',shirt='#3FA7E0',arm='down'):
        for d,f in person(x,y,sc,hair,mood,shirt,arm): s.P(d,f)
        return s
    def save(s,path): json.dump(dict(scenes=s.sc,note=s.note),open(path,'w'),ensure_ascii=False)
