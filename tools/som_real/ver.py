#!/usr/bin/env python3
"""Folha para rever o som: python3 ver.py video.mp4 receita.json saida.jpg (espectrograma, volume e marcas da receita)"""
import json,subprocess,sys
import numpy as np
from PIL import Image,ImageDraw
v,r,o=sys.argv[1:4];x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',v,'-ac','1','-ar','22050','-f','f32le','-'],capture_output=True).stdout,np.float32);N=1024;h=220
F=np.array([20*np.log10(np.abs(np.fft.rfft(x[i:i+N]*np.hanning(N)))[:400]+1e-3) for i in range(0,len(x)-N,h)]).T[::-1]
W=1600;im=Image.fromarray(np.clip((F+45)*3.2,0,255).astype(np.uint8)).resize((W,400)).convert('RGB');S=Image.new('RGB',(W,640),'white');S.paste(im,(0,0));d=ImageDraw.Draw(S);D=len(x)/22050
e=[20*np.log10(np.sqrt(np.mean(x[i:i+2205]**2))+1e-5) for i in range(0,len(x)-2205,1102)];d.line([(i*.05/D*W,560+(-e_-10)*2.2-60) for i,e_ in enumerate(e)],fill='red',width=2)
for k,c in enumerate(json.load(open(r))['camadas']):X=c['t']/D*W;d.line([(X,400),(X,640)],fill='#99c');d.text((X+2,402+(k%9)*12),c['som'],fill='black')
for t in range(0,int(D)+1):d.text((t/D*W,626),str(t),fill='blue')
S.save(o,quality=88);q=sorted(e);print(v.split('/')[-1],'fundo',round(q[len(q)//10]),'mediana',round(q[len(q)//2]),'máx',round(q[-1]))
