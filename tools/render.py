import cv2, numpy as np, subprocess, json, sys
from PIL import Image, ImageDraw, ImageFont
W,H,FPS=1080,1920,30
FB='/usr/share/fonts/opentype/inter/Inter-Bold.otf'; FR='/usr/share/fonts/opentype/inter/Inter-Regular.otf'
def load(p): return cv2.imread(p, cv2.IMREAD_COLOR)
def cover(img,w,h,z=1.0,dx=0.0):
    ih,iw=img.shape[:2]; s=max(w/iw,h/ih)*z
    M=np.float32([[s,0,w/2-iw*s/2+dx*w],[0,s,h/2-ih*s/2]]); return cv2.warpAffine(img,M,(w,h),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
def blurbg(img):
    small=cover(img,W//4,H//4,1.1); small=cv2.GaussianBlur(small,(0,0),12); bg=cv2.resize(small,(W,H)); return (bg*0.45).astype(np.uint8)
def text_layer(lines, y0, size=72, color=(255,255,255), kicker=None, sub=None, x=90):
    L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L); y=y0
    if kicker:
        f=ImageFont.truetype(FB,34); d.text((90,y),kicker,font=f,fill=(232,163,60,255),stroke_width=3,stroke_fill=(0,0,0,160)); y+=60
    f=ImageFont.truetype(FB,size)
    for l in lines: d.text((x,y),l,font=f,fill=color+(255,),stroke_width=5,stroke_fill=(0,0,0,170)); y+=int(size*1.18)
    if sub:
        f=ImageFont.truetype(FR,40); y+=10
        for l in sub: d.text((90,y),l,font=f,fill=(230,234,240,255),stroke_width=3,stroke_fill=(0,0,0,150)); y+=54
    a=np.array(L); return a[:,:,:3][:,:,::-1].copy(), a[:,:,3:4].astype(np.float32)/255
def label(lines,y,size=40): return text_layer(lines,y,size)
def blend(frame,layer):
    rgb,a=layer; return (frame*(1-a)+rgb*a).astype(np.uint8)
HANDLE=text_layer(['@invicta.porto.game'],1790,34)
def scene_frames(sc):
    n=int(sc['dur']*FPS); t=sc.get('type'); out=[]
    ov=text_layer(sc['title'],sc.get('ty',300),sc.get('size',76),kicker=sc.get('kicker'),sub=sc.get('sub')) if sc.get('title') else None
    if t=='fill':
        img=load(sc['img'])
        for i in range(n):
            u=i/max(1,n-1); f=cover(img,W,H,1.0+0.08*u,sc.get('pan',0)*(u-0.5)); out.append(f)
    elif t=='card':
        img=load(sc['img']); bg=blurbg(img); cw=1000; ch=int(cw*img.shape[0]/img.shape[1]); y=sc.get('cy',(H-ch)//2)
        for i in range(n):
            u=i/max(1,n-1); f=bg.copy(); card=cover(img,cw,ch,1.0+0.10*u); f[y:y+ch,40:40+cw]=card; out.append(f)
    elif t=='ba':
        a=load(sc['a']); b=load(sc['b']); cw=sc.get('cw',840); ch=int(cw*a.shape[0]/a.shape[1]); bg=blurbg(b)
        ya=sc.get('ya',560); yb=ya+ch+110; x0=(W-cw)//2
        la=text_layer(['ANTES'],ya-58,38); lb=text_layer(['DEPOIS'],yb-58,38)
        for i in range(n):
            u=i/max(1,n-1); z=sc.get('z0',1.0)+0.06*u; f=bg.copy()
            A=cover(a,cw,ch,z); B=cover(b,cw,ch,z); f[ya:ya+ch,x0:x0+cw]=A
            r=min(1,u/0.35); cut=int(cw*(1-(1-r)**3)); Bw=A.copy(); Bw[:, :cut]=B[:, :cut]; f[yb:yb+ch,x0:x0+cw]=Bw
            f=blend(blend(f,la),lb); out.append(f)
    elif t=='xfade':  # same view, several images crossfading (day->dusk->night)
        imgs=[load(p) for p in sc['imgs']]; k=len(imgs)
        for i in range(n):
            u=i/max(1,n-1); pos=u*(k-1); j=min(int(pos),k-2); w=pos-j; w=0 if w<0.35 else min(1,(w-0.35)/0.3)
            z=1.0+0.10*u; A=cover(imgs[j],W,H,z); B=cover(imgs[j+1],W,H,z); out.append(cv2.addWeighted(A,1-w,B,w,0))
    if ov: out=[blend(f,ov) for f in out]
    return out
def render(spec):
    scenes=spec['scenes']; total=sum(s['dur'] for s in scenes)
    subprocess.run(['python3','music.py',str(total),spec['out']+'.wav',spec.get('music','build')],check=True)
    p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',spec['out']+'.wav',
        '-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',spec['out']+'.tmp.mp4'],stdin=subprocess.PIPE)
    prev=None; X=int(0.35*FPS)
    for si,sc in enumerate(scenes):
        fr=scene_frames(sc)
        if prev is not None:
            for k in range(X):
                a=k/X; fr[k]=cv2.addWeighted(prev[-X+k] if len(prev)>=X else prev[-1],1-a,fr[k],a,0)
            for f in prev[:-X]: p.stdin.write(blend(f,HANDLE).tobytes())
        prev=fr
    for f in prev: p.stdin.write(blend(f,HANDLE).tobytes())
    p.stdin.close(); assert p.wait()==0
    import os; os.replace(spec['out']+'.tmp.mp4',spec['out']+'.mp4')
if __name__=='__main__': render(json.load(open(sys.argv[1])))
