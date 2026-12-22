#!/usr/bin/env python3
"""Reel vertical a partir de vídeos de jogo (horizontais ou verticais), com texto da Invicta.
  python3 vreel.py spec.json saida.mp4
spec: {"id","mood","segments":[{"src","start","dur","kicker"?,"title":[linhas],"label"?,"x_off"?}],"end":{"title":[...],"dur"}}"""
import json, subprocess, sys, pathlib, tempfile
from PIL import Image, ImageDraw, ImageFont
FB='/usr/share/fonts/opentype/inter/Inter-Bold.otf'
MUSIC='/home/claude/ig-media/tools/reels/music2.py'
W,H,FGH=1080,1920,1000
def overlay(seg, path, end=False):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im); y=seg.get('ty',230)
    if end:
        im=Image.new('RGBA',(W,H),(12,12,14,235)); d=ImageDraw.Draw(im); y=760
    if seg.get('kicker'):
        d.text((92,y),seg['kicker'],font=ImageFont.truetype(FB,34),fill=(232,163,60,255),stroke_width=3,stroke_fill=(0,0,0,160)); y+=62
    f=ImageFont.truetype(FB,seg.get('size',70))
    for l in seg.get('title',[]):
        d.text((92,y),l,font=f,fill=(255,255,255,255),stroke_width=5,stroke_fill=(0,0,0,170)); y+=int(seg.get('size',70)*1.18)
    if seg.get('label'):
        lf=ImageFont.truetype(FB,40); tw=d.textlength(seg['label'],font=lf)
        d.rounded_rectangle((92,1500,92+tw+56,1572),radius=36,fill=(232,163,60,255)); d.text((120,1511),seg['label'],font=lf,fill=(12,12,14,255))
    d.text((92,1790),'@invicta.porto.game',font=ImageFont.truetype(FB,32),fill=(255,255,255,220),stroke_width=2,stroke_fill=(0,0,0,140))
    im.save(path)
def probe(src):
    w,h=subprocess.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height','-of','csv=p=0',src]).decode().strip().strip(',').split(',')[:2]
    return int(w),int(h)
def main():
    spec=json.load(open(sys.argv[1])); out=sys.argv[2]; work=pathlib.Path(tempfile.mkdtemp()); parts=[]
    segs=spec['segments']+([dict(spec['end'],_end=True)] if spec.get('end') else [])
    for i,s in enumerate(segs):
        png=work/f'o{i}.png'; overlay(s,png,s.get('_end',False)); part=work/f'p{i}.mp4'
        if s.get('_end'):
            src=segs[i-1]; st=src['start']+src['dur']; s2=dict(src,start=st-0.05)
            s2.update(dur=s['dur']); s=dict(s2,_end=True)
        w,h=probe(s['src']); xo=s.get('x_off',0)
        if h>w and abs(w/h-W/H)<0.02:
            fc=f"[0:v]fps=30,scale={W}:{H},setsar=1[v0]"
        elif h>w:
            fh=min(int(h*W/w)//2*2,1300); y0=max((H-fh)//2,430) if fh<=1260 else (H-fh)//2
            fc=(f"[0:v]fps=30,split[a][b];[a]scale=-2:{H},crop={W}:{H},boxblur=28:4,eq=brightness=-0.12[bg];"
                f"[b]scale={W}:-2,crop={W}:{fh}[fg];[bg][fg]overlay=0:{y0},setsar=1[v0]")
        elif s.get('fgh'):
            g=int(s['fgh'])//2*2
            fc=(f"[0:v]fps=30,split[a][b];[a]scale=-2:{H},crop={W}:{H},boxblur=28:4,eq=brightness=-0.12[bg];"
                f"[b]scale=-2:{g},crop={W}:{g}:(iw-{W})/2+{xo}:0[fg];[bg][fg]overlay=0:{(H-g)//2},setsar=1[v0]")
        else:
            fc=(f"[0:v]fps=30,split[a][b];[a]scale=-2:{H},crop={W}:{H},boxblur=28:4,eq=brightness=-0.12[bg];"
                f"[b]scale=-2:{int(FGH*s.get('zoom',1))//2*2},crop={W}:{FGH}:(iw-{W})/2+{xo}:(ih-{FGH})/2[fg];[bg][fg]overlay=0:{(H-FGH)//2},setsar=1[v0]")
        fc+=";[v0][1:v]overlay=0:0,format=yuv420p"
        if s.get('_end'): fc=fc.replace("[v0][1:v]","[v0]boxblur=20:3[vb];[vb][1:v]")
        subprocess.run(['ffmpeg','-y','-loglevel','error','-ss',str(s['start']),'-t',str(s['dur']),'-i',s['src'],'-loop','1','-i',str(png),
            '-filter_complex',fc,'-t',str(s['dur']),'-an','-c:v','libx264','-preset','veryfast','-crf','20','-maxrate','4500k','-bufsize','9000k','-r','30',str(part)],check=True)
        parts.append(part)
    (work/'l.txt').write_text(''.join(f"file '{p}'\n" for p in parts))
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',str(work/'l.txt'),'-c','copy',str(work/'v.mp4')],check=True)
    dur=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(work/'v.mp4')]))
    subprocess.run([sys.executable,MUSIC,str(dur),str(work/'a.wav'),spec['id'],spec.get('mood','calm')],check=True)
    tmp=out+'.tmp.mp4'
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',str(work/'v.mp4'),'-i',str(work/'a.wav'),'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','128k','-ar','44100',
        '-af',f'afade=t=out:st={dur-1.5}:d=1.5','-shortest','-movflags','+faststart',tmp],check=True)
    pathlib.Path(tmp).rename(out); print(out, round(dur,1))
main()
